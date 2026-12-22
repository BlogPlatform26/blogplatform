const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');
const { webcrypto } = require('node:crypto');

// Run the actual template script with lightweight form/storage adapters.
const template = readFileSync(join(__dirname, 'templates/blog/settings/_posts_tab.html'), 'utf8');
const source = template.match(/<script id="newPostAutoDraftScript">([\s\S]*?)<\/script>/)[1];
const settings = readFileSync(join(__dirname, 'templates/blog/blog_settings.html'), 'utf8');
const receipt = settings.match(/<script id="savedPostRevision">([\s\S]*?)<\/script>/)[1];
function acknowledge(owner, local, session, saved) {
    if (!saved) return;
    runInNewContext(receipt.replace('{{ request.user.id }}', owner)
        .replace('{{ request.session.saved_post_revision|escapejs }}', saved),
        { localStorage: local, sessionStorage: session });
}
function storage() {
    const values = new Map();
    return { getItem: key => values.get(key) ?? null,
        setItem: (key, value) => values.set(key, String(value)),
        removeItem: key => values.delete(key) };
}
function page(owner, local, session, { bound = false, title = '', content = '', video = '', saved = '' } = {}) {
    acknowledge(owner, local, session, saved);
    const events = {}, documentEvents = {}, editorEvents = {}, windowEvents = {};
    const fields = Object.fromEntries(['id_title', 'id_content', 'id_video_url', 'id_tags_input',
        'id_publish_at', 'id_allow_comments', 'newPostNextUrl', 'newPostRevision'].map(id => [id, { value: '', checked: true }]));
    fields.id_title.value = title;
    fields.id_content.value = content;
    fields.id_video_url.value = video;
    let html = content;
    const form = {
        dataset: { localDraftKey: `blogplatform_new_post_draft_${owner}`, bound: String(bound) },
        valid: true, submissions: 0,
        addEventListener: (name, callback) => { events[name] = callback; },
        querySelector: () => null, querySelectorAll: () => [],
        reportValidity() { return this.valid; },
        requestSubmit() { this.submissions++; events.submit?.(); }
    };
    const editor = { status: 'ready', getData: () => html, setData: value => { html = value; },
        updateElement: () => { fields.id_content.value = html; },
        on: (name, callback) => { editorEvents[name] = callback; } };
    const document = {
        getElementById: id => id === 'newPostForm' ? form : id === 'newPostSaveDraftButton' ? {} : fields[id],
        addEventListener: (name, callback) => { documentEvents[name] = callback; },
        createElement: () => ({ set innerHTML(value) { this.textContent = value.replace(/<[^>]*>/g, ''); } })
    };
    const CKEDITOR = { instances: { id_content: editor } };
    runInNewContext(source, { document, crypto: webcrypto,
        window: { CKEDITOR, addEventListener(name, callback) { windowEvents[name] = callback; }, location: {} },
        CKEDITOR, localStorage: local, sessionStorage: session, CSS: { escape: value => value },
        setTimeout: callback => callback() });
    documentEvents.DOMContentLoaded();
    return { form, fields, html: () => html,
        back(revision = '') {
            acknowledge(owner, local, session, revision);
            windowEvents.pageshow({ persisted: true });
        },
        blur() { events.change(); },
        typeVideo(value) { fields.id_video_url.value = value; events.input(); },
        type(newTitle, newContent) { fields.id_title.value = newTitle; html = newContent; events.input(); },
        navigate() { const link = { href: '/blog/settings/?tab=postovi&post_filter=draft',
            target: '', getAttribute: () => '?tab=postovi&post_filter=draft' };
            documentEvents.click({ target: { closest: () => link }, preventDefault() {} }); }
    };
}

test('two authors retain their own drafts through account switches and reload', () => {
    const local = storage(), session = storage();
    page('A', local, session).type('A title', '<p><strong>A content</strong></p>');
    const b = page('B', local, session);
    assert.equal(b.fields.id_title.value, '');
    assert.equal(b.html(), '');
    b.type('B title', '<p>B content</p>');
    const aReload = page('A', local, session);
    assert.equal(aReload.fields.id_title.value, 'A title');
    assert.equal(aReload.html(), '<p><strong>A content</strong></p>');
    assert.equal(page('B', local, session).fields.id_title.value, 'B title');
});

test('legacy unowned data is never attributed to a newly signed-in author', () => {
    const local = storage(), session = storage();
    local.setItem('blogplatform_new_post_form', JSON.stringify({ title: 'Unknown owner', content: '<p>Private</p>' }));
    const p = page('B', local, session);
    assert.equal(p.fields.id_title.value, '');
    assert.equal(p.html(), '');
    assert.notEqual(local.getItem('blogplatform_new_post_form'), null);
});

test('a successful automatic save clears only its matching draft', () => {
    const local = storage(), session = storage();
    const a = page('A', local, session); a.type('A title', '<p>A content</p>'); a.navigate();
    page('B', local, session).type('B title', '<p>B content</p>');
    const saved = a.fields.newPostRevision.value;
    assert.match(saved, /^[0-9a-f]{32}$/);
    assert.equal(page('A', local, session, { saved }).fields.id_title.value, '');
    assert.equal(page('B', local, session).fields.id_title.value, 'B title');
});

test('server-bound retry wins over saved local values', () => {
    const local = storage(), session = storage();
    const a = page('A', local, session); a.type('Old', '<p>Old</p>'); a.navigate();
    const retry = page('A', local, session, { bound: true, title: ' ', content: '<p>Keep invalid submission</p>' });
    assert.equal(retry.fields.id_title.value, ' ');
    assert.equal(retry.html(), '<p>Keep invalid submission</p>');
});

test('browser-invalid navigation can be corrected without freezing autosave', () => {
    const p = page('A', storage(), storage()); p.type('Title', '<p>Content</p>');
    p.form.valid = false; p.navigate(); assert.equal(p.form.submissions, 0);
    p.form.valid = true; p.navigate(); assert.equal(p.form.submissions, 1);
});

test('video-only draft survives reload and blocked navigation without crossing accounts', () => {
    const local = storage(), session = storage();
    const video = 'https://youtu.be/abcdefghijk';
    const a = page('A', local, session); a.typeVideo(video);
    assert.equal(page('A', local, session).fields.id_video_url.value, video);
    assert.equal(page('B', local, session).fields.id_video_url.value, '');
    a.form.valid = false; a.navigate();
    assert.equal(a.form.submissions, 0);
    assert.equal(page('A', local, session).fields.id_video_url.value, video);
});

test('bound video retry takes precedence and removing video persists', () => {
    const local = storage(), session = storage();
    const a = page('A', local, session); a.type('Title', '<p>Body</p>');
    a.typeVideo('https://youtu.be/abcdefghijk'); a.navigate();
    const retry = page('A', local, session, {bound:true, title:'Title', content:'<p>Body</p>', video:'https://example.invalid/video'});
    assert.equal(retry.fields.id_video_url.value, 'https://example.invalid/video');
    retry.typeVideo('');
    assert.equal(page('A', local, session).fields.id_video_url.value, '');
    assert.equal(page('A', local, session).fields.id_title.value, 'Title');
    const emptyLocal = storage();
    page('A', emptyLocal, storage()).typeVideo('   ');
    assert.equal(emptyLocal.getItem('blogplatform_new_post_draft_A'), null);
});

test('manual submit and navigation retain content and video without acknowledgement', () => {
    for (const manual of [true, false]) {
        const local = storage(), session = storage();
        const a = page('A', local, session);
        a.type('First', '<p>Unsent</p>');
        a.typeVideo('https://youtu.be/abcdefghijk');
        if (manual) a.form.requestSubmit();
        else a.navigate();
        assert.equal(a.form.submissions, 1);
        const retry = page('A', local, session);
        assert.equal(retry.fields.id_title.value, 'First');
        assert.equal(retry.html(), '<p>Unsent</p>');
        assert.equal(retry.fields.id_video_url.value, 'https://youtu.be/abcdefghijk');
        retry.form.requestSubmit();
        const saved = retry.fields.newPostRevision.value;
        assert.equal(page('A', local, session, { saved }).html(), '');
    }
});

test('older tab blur, navigation, delayed acknowledgement and Back preserve the newer draft', () => {
    for (const late of [false, true]) {
        const local = storage(), session = storage();
        const a = page('A', local, session);
        a.type('Old', '<p>Old</p>');
        const b = page('A', local, storage());
        if (!late) b.type('New', '<p>New</p>');
        a.blur();
        a.navigate();
        const saved = a.fields.newPostRevision.value;
        if (late) b.type('New', '<p>New</p>');
        a.back(saved);
        assert.equal(a.html(), '<p>New</p>');
        assert.equal(page('A', local, session, { saved }).fields.id_title.value, 'New');
    }
});

test('Back after failure releases navigation and tracks immediate edits', () => {
    const local = storage(), session = storage();
    const a = page('A', local, session);
    a.type('First', '<p>First</p>');
    a.navigate();
    a.back();
    assert.equal(a.fields.newPostNextUrl.value, '');
    a.type('Corrected', '<p>Second</p>');
    assert.equal(page('A', local, session).html(), '<p>Second</p>');
    a.navigate();
    assert.equal(a.form.submissions, 2);
    a.back(a.fields.newPostRevision.value);
    assert.equal(a.html(), '');
    assert.equal(page('A', local, session).fields.id_title.value, '');
});

test('a per-author draft predating revisions can be recovered and acknowledged', () => {
    const local = storage(), session = storage();
    local.setItem('blogplatform_new_post_draft_A', JSON.stringify({ title: 'Older format', content: '<p>Safe</p>' }));
    const a = page('A', local, session);
    assert.equal(a.html(), '<p>Safe</p>');
    a.navigate();
    const saved = a.fields.newPostRevision.value;
    assert.match(saved, /^[0-9a-f]{32}$/);
    assert.equal(page('A', local, session, { saved }).html(), '');
});

// Submission recovery uses only this tab, the current account and the exact editor.
const recoveryTemplate = readFileSync(join(__dirname, 'templates/blog/components/post_submission_recovery.html'), 'utf8');
const recoverySource = recoveryTemplate.match(/<script id="postSubmissionRecovery">([\s\S]*?)<\/script>/)[1];
const receiptTemplate = readFileSync(join(__dirname, 'templates/blog/components/post_submission_receipts.html'), 'utf8');
const cleanupSource = receiptTemplate.match(/<script id="clearSavedEditorCopies">([\s\S]*?)<\/script>/)[1];

function submission(sessionStorage, owner = '1', post = '42', bound = 'false') {
    const events = {};
    const panel = {
        hidden: true, dataset: { owner, post, bound },
        querySelectorAll: () => ['restore', 'discard'].map(key => ({
            addEventListener(name, fn) { events[key] = fn; }
        }))
    };
    const elements = {};
    for (const key of ['title', 'content', 'tags_input', 'video_url', 'publish_at', 'category',
        'allow_comments', 'creation_key', 'editor_revision', 'delete_image', 'image', 'csrfmiddlewaretoken']) {
        elements[key] = { value: '', focus() {} };
    }
    const form = {
        elements, id: 'editPostForm',
        addEventListener(name, fn) { events[name] = fn; },
        querySelector: name => name === '.post-recovery' ? panel : null,
        querySelectorAll: () => []
    };
    const document = { currentScript: { closest: () => form } };
    runInNewContext(recoverySource, { window: {}, crypto: webcrypto, document, sessionStorage });
    return { events, elements, panel };
}

test('recovery requires the same author and editor, leaves bound errors intact and excludes sensitive fields', () => {
    const tab = storage();
    const first = submission(tab);
    first.elements.title.value = 'Draft';
    first.elements.content.value = '<p>Draft text</p>';
    first.elements.allow_comments.checked = true;
    first.elements.video_url.value = 'https://youtu.be/abcdefghijk';
    for (const name of ['csrfmiddlewaretoken', 'delete_image', 'image']) first.elements[name].value = 'excluded';
    first.events.submit({});
    assert.doesNotMatch(tab.getItem('post_submission:1:editPostForm:42'), /excluded/);
    assert.ok(submission(tab, '2').panel.hidden);
    assert.ok(submission(tab, '1', '43').panel.hidden);
    assert.ok(submission(tab, '1', '42', 'true').panel.hidden);
    const returned = submission(tab);
    assert.equal(returned.panel.hidden, false);
    assert.equal(returned.elements.title.value, '');
    returned.events.restore();
    for (const name of ['title', 'content', 'video_url']) {
        assert.equal(returned.elements[name].value, first.elements[name].value);
    }
    assert.ok(returned.elements.allow_comments.checked);
    submission(tab).events.discard();
    assert.ok(submission(tab).panel.hidden);
});

test('a receipt removes only matching copies of the signed-in author', () => {
    const tab = storage();
    const keys = ['1:editPostForm:42', '1:editPostForm:43', '2:editPostForm:42'].map(k => 'post_submission:' + k);
    keys.forEach((key, index) => tab.setItem(key, JSON.stringify({ revision: index === 1 ? 'other' : 'saved' })));
    const document = { getElementById: () => ({ textContent: '["saved"]' }) };
    runInNewContext(cleanupSource.replace('{{ request.user.pk }}', '1'),
        { document, sessionStorage: { ...tab, length: keys.length, key: i => keys[i] } });
    assert.equal(tab.getItem(keys[0]), null);
    assert.ok(tab.getItem(keys[1]));
    assert.ok(tab.getItem(keys[2]));
});

test('unavailable tab storage does not prevent submit or send a false receipt', () => {
    const fail = () => { throw new Error('unavailable'); };
    const page = submission({ getItem: fail, setItem: fail });
    page.events.submit({});
    assert.equal(page.elements.editor_revision.value, '');
    assert.ok(page.panel.hidden);
});

test('standalone retry keeps its creation key, even though its submission receipt is new', () => {
    const tab = storage();
    const first = submission(tab, '1', 'new');
    first.elements.creation_key.value = 'a'.repeat(32);
    first.events.submit({});
    const retry = submission(tab, '1', 'new');
    retry.elements.creation_key.value = 'b'.repeat(32);
    retry.events.restore();
    retry.events.submit({});
    assert.equal(retry.elements.creation_key.value, first.elements.creation_key.value);
    assert.notEqual(retry.elements.editor_revision.value, first.elements.editor_revision.value);
});
