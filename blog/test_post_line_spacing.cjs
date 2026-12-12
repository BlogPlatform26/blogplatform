const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');

const template = readFileSync(join(__dirname, 'templates/blog/components/post_line_spacing.html'), 'utf8');
const source = template.match(/<script[^>]*>([\s\S]*?)<\/script>/)[1]
    .replace(/{% if dashboard_spacing %}[\s\S]*?{% endif %}/, '');

function editorWithBlock(...attributes) {
    const maps = attributes.map(data => new Map(Object.entries(data)));
    const blocks = maps.map(attrs => ({
        getAttributes: () => attrs.entries(),
        hasAttribute: key => attrs.has(key),
        getAttribute: key => attrs.get(key),
    }));
    const events = {};
    let change;
    const select = {
        options: ['1', '1.15', '1.5', '2', '2.5', '3'].map(value => ({ value })),
        add(option) { this.options.unshift(option); },
        addEventListener(event, fn) { if (event === 'change') change = fn; },
    };
    const toolbar = { querySelector: () => null, insertBefore() {} };
    const doc = {
        on(event, fn) { events[event] = fn; },
        selection: {
            getSelectedBlocks: () => blocks.values(),
            on(event, fn) { events[event] = fn; },
        },
    };
    const editor = {
        sourceElement: { id: 'post' },
        ui: { view: { toolbar: { element: toolbar } } },
        editing: { view: { focus() {} } },
        model: {
            document: doc,
            change(fn) {
                fn({ setAttribute(key, value, target) {
                    maps[blocks.indexOf(target)].set(key, value);
                } });
                events['change:data']();
            },
        },
    };
    runInNewContext(source, {
        document: { createElement: () => ({ querySelector: () => select }), addEventListener() {} },
        window: { ckeditorRegisterCallback: install => install(editor) },
        setTimeout: fn => fn(),
        Option: function (label, value) { this.value = value; },
    });
    return { select, events, attrs: maps[0], maps, choose(value) { select.value = value; change(); } };
}

test('editing imported spacing preserves sibling styles and immutable undo data', () => {
    const original = { styles: { 'line-height': '2', color: 'red' }, classes: ['keep'] };
    const { select, events, attrs, choose } = editorWithBlock({ htmlH2Attributes: original });
    assert.equal(select.value, '2');
    choose('2.5');
    assert.equal(attrs.size, 1);
    assert.equal(attrs.get('htmlH2Attributes').styles['line-height'], '2.5');
    assert.equal(attrs.get('htmlH2Attributes').styles.color, 'red');
    assert.deepEqual(attrs.get('htmlH2Attributes').classes, ['keep']);
    assert.equal(original.styles['line-height'], '2');
    attrs.set('htmlH2Attributes', original);
    events['change:data']();
    assert.equal(select.value, '2');
});

test('fresh paragraph and undo without a stored style return to the default', () => {
    const { select, events, attrs, choose } = editorWithBlock({});
    assert.equal(select.value, '1.5');
    choose('2');
    assert.equal(attrs.get('bpLineHeight'), '2');
    attrs.clear();
    events['change:data']();
    assert.equal(select.value, '1.5');
});

test('standalone readback inserts a saved dashboard choice once', () => {
    const { select, events, attrs } = editorWithBlock({ htmlPAttributes: { styles: { 'line-height': '0.8' } } });
    events['change:range']();
    assert.equal(select.value, '0.8');
    assert.equal(select.options.filter(o => o.value === '0.8').length, 1);
    attrs.clear();
    events['change:range']();
    assert.equal(select.value, '1.5');
});

test('mixed spacing lets the first value be applied to all blocks and tracks undo', () => {
    const imported = { styles: { 'line-height': '2', 'text-align': 'center' } };
    const { select, events, maps, choose } = editorWithBlock(
        { htmlH2Attributes: imported }, { bpLineHeight: '2' }, { bpLineHeight: '1.15' }
    );
    assert.match(source, /<option value="" disabled hidden>Razni<\/option>/);
    assert.equal(select.value, '');
    choose('');
    assert.equal(maps[2].get('bpLineHeight'), '1.15');
    choose('2');
    assert.equal(select.value, '2');
    assert.equal(maps[2].get('bpLineHeight'), '2');
    assert.equal(maps[0].get('htmlH2Attributes').styles['text-align'], 'center');
    maps[2].set('bpLineHeight', '1.15');
    events['change:data']();
    assert.equal(select.value, '');
});

test('inherited and explicitly set default spacing are distinct in either order', () => {
    for (const pair of [[{}, { bpLineHeight: '1.5' }], [{ bpLineHeight: '1.5' }, {}]]) {
        const { select, choose, maps } = editorWithBlock(...pair);
        assert.equal(select.value, '');
        choose('1.5');
        assert.equal(select.value, '1.5');
        assert.ok(maps.every(attrs => attrs.get('bpLineHeight') === '1.5'));
    }
});
