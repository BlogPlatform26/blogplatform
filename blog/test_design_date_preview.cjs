const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = readFileSync(join(__dirname, 'static/blog/js/design_live_editor.js'), 'utf8');

function preview(mobile = true) {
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
            if (selector.includes('[data-live-background-color]')) return [background];
            if (selector === '[data-reset-card]') return [reset];
            return [];
        },
        addEventListener(type, fn) { if (type === 'DOMContentLoaded') fn(); },
    };
    const window = {
        designLiveEditorDefaults: { date }, designLiveEditorConfig: { supportsBackgroundEditor: true },
        matchMedia: () => ({ matches: mobile }), addEventListener() {},
    };
    vm.runInNewContext(source, { document, window, setTimeout: fn => fn() });
    return { fields, background, reset, frame: nodes.designLivePreviewFrame,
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
