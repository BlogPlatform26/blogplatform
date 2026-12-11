const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');

// Run the actual template script with lightweight form/storage adapters.
const template = readFileSync(join(__dirname, 'templates/blog/settings/_posts_tab.html'), 'utf8');
const source = template.match(/<script id="newPostAutoDraftScript">([\s\S]*?)<\/script>/)[1];
function storage() {
    const values = new Map();
    return { getItem: key => values.get(key) ?? null,
        setItem: (key, value) => values.set(key, String(value)),
        removeItem: key => values.delete(key) };
}
function page(owner, local, session, { bound = false, title = '', content = '', video = '' } = {}) {
    const events = {}, documentEvents = {}, editorEvents = {};
    const fields = Object.fromEntries(['id_title', 'id_content', 'id_video_url', 'id_tags_input',
        'id_publish_at', 'id_allow_comments', 'newPostNextUrl'].map(id => [id, { value: '', checked: true }]));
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
    runInNewContext(source, { document, window: { CKEDITOR, addEventListener() {}, location: {} },
        CKEDITOR, localStorage: local, sessionStorage: session, CSS: { escape: value => value },
        setTimeout: callback => callback() });
    documentEvents.DOMContentLoaded();
    return { form, fields, html: () => html,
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

test('an automatic-save clear flag affects only its own author', () => {
    const local = storage(), session = storage();
    const a = page('A', local, session); a.type('A title', '<p>A content</p>'); a.navigate();
    page('B', local, session).type('B title', '<p>B content</p>');
    assert.equal(page('A', local, session).fields.id_title.value, '');
    assert.equal(page('B', local, session).fields.id_title.value, 'B title');
});

test('server-bound retry wins over saved local values and automatic-save clearing', () => {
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
