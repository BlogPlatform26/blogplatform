const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = readFileSync(join(__dirname, 'static/blog/js/design_live_editor.js'), 'utf8');

function preview(mobile = true, simple = false) {
    const properties = new Map();
    const style = { setProperty: (key, value) => properties.set(key, value) };
    const sheets = {};
    const contentDocument = {
        body: { style }, documentElement: { style },
        getElementById: id => sheets[id],
        createElement: () => ({}),
        head: { appendChild(sheet) { sheets[sheet.id] = sheet; } },
        querySelectorAll: () => [],
    };
    for (const element of [contentDocument.documentElement, contentDocument.body]) {
        Object.assign(element, { clientWidth: 1345, scrollWidth: 1345, offsetWidth: 1345 });
    }
    const date = { style: 'card', effect: 'solid', color1: '#c97d27', color2: '#7a8a92', size: '100' };
    const fields = {};
    for (const [key, value] of Object.entries(date)) {
        fields['post_date_' + key.replace('color', 'color_')] = { value };
    }
    const background = { name: 'content_background_color', value: '#14283b',
        addEventListener(type, fn) { this[type] = fn; } };
    fields[background.name] = background;
    const reset = { dataset: { resetCard: 'date' }, addEventListener(type, fn) { this[type] = fn; } };
    const nodes = {
        designLivePreviewFrame: { contentDocument, style: {}, addEventListener() {} },
        editor_content_background_color: background,
        editorDefaultDateStyle: {
            dataset: { day: '#914c0b', text: '#465d69', body: '#ecf4ff' },
            content: { textContent: 'default date rules' },
        },
    };
    const document = {
        getElementById: id => nodes[id],
        body: { dataset: {} },
        querySelector: selector => fields[selector.match(/^\[name="(.+)"\]$/)?.[1]],
        querySelectorAll(selector) {
            if (selector.includes('[data-live-background-color]')) return [background, fields.box_background_color].filter(Boolean);
            if (selector === '[data-reset-card]') return [reset];
            return [];
        },
        addEventListener(type, fn) { if (type === 'DOMContentLoaded') fn(); },
    };
    const window = {
        designLiveEditorDefaults: { date }, designLiveEditorConfig: { supportsBackgroundEditor: true },
        matchMedia: () => ({ matches: mobile }), addEventListener() {},
    };
    const heading = {};
    const sidebar = {
        style: { setProperty(key, value) { sidebar[key] = value; } },
        classList: { toggle(key, value) { sidebar[key] = value; } },
    };
    if (simple) {
        window.designLiveEditorConfig.activeTemplate = simple === true ? 'simple_retro' : simple;
        for (const part of ['blog', 'post', 'box']) {
            fields[part + '_title_color'] = { value: '#4a9aa6' };
            fields[part + '_title_size'] = { value: '24' };
            window.designLiveEditorDefaults[part] = { color: '#4a9aa6' };
        }
        fields.box_title_color.value = window.designLiveEditorDefaults.box.color = '#5a5146';
        background.defaultValue = background.value = '#fbfaf6';
        Object.assign(nodes.editorDefaultDateStyle.dataset, {
            body: '#5c564d', defaultBody: '#5c564d', defaultSurface: '#fbfaf6',
        });
        if (simple !== true) {
            fields.box_title_color.value = window.designLiveEditorDefaults.box.color = '#4c5961';
            nodes.editorDefaultDateStyle.dataset.defaultBox = '#fffefb';
            nodes.editorDefaultDateStyle.dataset.body = '#57534e';
            nodes.editor_box_background_color = fields.box_background_color = {
                name: 'box_background_color', value: '#fffefb', addEventListener(type, fn) { this[type] = fn; },
            };
        }
        nodes.editorSimpleTitles = { textContent: JSON.stringify({ paper: '#2f6870' }) };
        nodes.editorReaderStyle = { content: { textContent: 'reader rules' } };
        contentDocument.querySelectorAll = selector => {
            if (selector === '.blog-main-right-column--simple-retro' || selector === '.blog-main-layout-row') return [sidebar];
            const key = selector.includes('[id^="comments-"]') ? 'comments'
                : selector.includes('.blog-post-entry h4') ? 'article' : '';
            return key ? [{ classList: { contains: () => false }, style: { setProperty(name, value) {
                if (name === '-webkit-text-fill-color') heading[key] = value;
            } } }] : [];
        };
    }
    vm.runInNewContext(source, { document, window, setTimeout: fn => fn() });
    return { fields, background, reset, heading, sidebar,
        reader: () => sheets['design-live-editor-dynamic-style'].textContent,
        frame: nodes.designLivePreviewFrame,
        ink: () => ['day', 'text'].map(key => properties.get('--preview-date-' + key)),
        css: () => sheets['blogplatform-live-date-override-style'].textContent };
}

test('date ink follows unsaved card changes without overwriting the selected color', () => {
    const p = preview();
    assert.deepEqual(p.ink(), ['#ecf4ff', '#ecf4ff']);
    p.background.value = '#fff6df';
    p.background.input();
    assert.deepEqual(p.ink(), ['#914c0b', '#465d69']);
    p.background.value = '#777777';
    p.background.change();
    assert.deepEqual(p.ink(), ['#000000', '#000000']);
    assert.equal(p.fields.post_date_color_1.value, '#c97d27');
});

test('each explicit date choice survives background changes until reset', () => {
    const p = preview();
    for (const [field, value] of Object.entries({
        style: 'ribbon', effect: 'duo', color_1: '#123456', color_2: '#456789',
    })) {
        p.fields['post_date_' + field].value = value;
        p.background.input();
        assert.match(p.css(), /-webkit-text-fill-color/);
        p.reset.click();
        assert.equal(p.css(), 'default date rules');
    }
    p.fields.post_date_size.value = '120';
    p.background.input();
    assert.equal(p.css(), 'default date rules');
});

test('a temporary scrollbar cannot shrink the desktop preview on repeated edits', () => {
    const p = preview(false);
    assert.equal(p.frame.style.width, '1360px');
    const doc = p.frame.contentDocument;
    for (const width of [1330, 1315, 1510, 1330]) {
        for (const element of [doc.documentElement, doc.body]) {
            Object.assign(element, { clientWidth: 1330, scrollWidth: width, offsetWidth: 1330 });
        }
        p.background.input();
        assert.equal(p.frame.style.width, Math.max(1360, width) + 'px');
    }
    assert.equal(preview().frame.style.width, '320px');
});

test('Simple preview matches paper, custom reader surface and return without saving', () => {
    const p = preview(true, true);
    assert.deepEqual(p.heading, { article: '#2f6870', comments: '#2f6870' });
    p.background.value = '#14283b';
    p.background.input();
    assert.deepEqual(p.heading, { article: '#4a9aa6', comments: '#ffffff' });
    assert.match(p.reader(), /reader rules/);
    assert.match(p.reader(), /transition-property: box-shadow/);
    assert.match(p.reader(), /--retro-profile-link: #ffffff/);
    assert.match(p.reader(), /--simple-name-gradient: var\(--simple-name-light\)/);
    p.background.value = '#777777';
    p.background.change();
    assert.deepEqual(p.heading, { article: '#000000', comments: '#000000' });
    assert.match(p.reader(), /--simple-name-gradient: none/);
    p.background.value = p.background.defaultValue;
    p.background.input();
    assert.doesNotMatch(p.reader(), /reader rules/);
    assert.deepEqual(p.heading, { article: '#2f6870', comments: '#2f6870' });
    assert.equal(p.fields.post_title_color.value, '#4a9aa6');
});

test('Retro sidebar follows unsaved paper, manual titles and reset without changing inputs', () => {
    const p = preview(true, true);
    for (const [paper, title, expected] of [
        ['#14283b', '#5a5146', '#ffffff'],
        ['#14283b', '#bf7040', '#bf7040'],
        ['#777777', '#5a5146', '#000000'],
        ['#fbfaf6', '#5a5146', '#5a5146'],
    ]) {
        p.fields.box_title_color.value = title;
        p.background.value = paper;
        p.background.input();
        assert.equal(p.sidebar['has-custom-paper'], paper !== '#fbfaf6');
        assert.equal(p.sidebar['--box-title-color'], expected);
        assert.equal(p.fields.box_title_color.value, title);
    }
});

test('Image and Pattern panels respond to box changes independently of article color', () => {
    for (const theme of ['simple_image', 'simple_pattern']) {
        const p = preview(true, theme);
        const box = p.fields.box_background_color;
        for (const [surface, title, ink, month] of [
            ['#14283b', '#4c5961', '#ffffff', '#ffffff'],
            ['#14283b', '#bf7040', '#ffffff', '#bf7040'],
            ['#777777', '#4c5961', '#000000', '#000000'],
            ['#fffefb', '#4c5961', '#57534e', '#4c5961'],
        ]) {
            p.fields.box_title_color.value = title;
            box.value = surface;
            box.input();
            assert.equal(p.sidebar['--box-title-color'], title);
            assert.equal(p.sidebar['--panel-text'], ink);
            assert.equal(p.sidebar['--panel-month'], month);
            assert.equal(p.sidebar['--panel-surface'], surface);
            assert.equal(p.sidebar['--panel-arrow'], surface === '#fffefb' ? 'initial' : 'transparent');
            assert.equal(p.fields.box_title_color.value, title);
            assert.equal(p.background.value, p.background.defaultValue);
        }
    }
});
