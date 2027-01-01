const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');

const template = readFileSync(join(__dirname, 'templates/blog/base.html'), 'utf8');
const render = template.slice(template.indexOf('function renderAnalyticsMap('), template.indexOf('function initAllAnalyticsMaps('));

for (const [style, library] of [['map', 'L'], ['globe', 'Globe']]) {
    test(style + ' distinguishes missing locations from unavailable rendering and recovers on refresh', () => {
        const card = { hidden: false };
        const message = { hidden: true };
        const wrapper = { querySelector: selector => selector === '.analytics-map-unavailable' && message };
        const container = {
            dataset: { mapStyle: style },
            closest: selector => ({ '.analytics-map-card': card, '[data-analytics-map-wrapper]': wrapper })[selector],
        };
        const window = {};
        const calls = [];
        const draw = runInNewContext(render + 'renderAnalyticsMap', {
            window,
            renderLeafletMap: (el, points) => calls.push(['map', el, points]),
            renderGlobe: (el, points) => calls.push(['globe', el, points]),
        });

        draw(container, []);
        assert.equal(message.hidden, false);
        assert.equal(card.hidden, true);
        assert.equal(message.textContent, 'Još nema spremljenih lokacija.');
        const locations = [{ latitude: 0, longitude: 0, count: 1 }];
        draw(container, locations);
        assert.equal(message.textContent, 'Prikaz lokacija trenutačno nije dostupan.');
        assert.equal(calls.length, 0);

        window[library] = {};
        draw(container, locations);
        assert.equal(message.hidden, true);
        assert.equal(card.hidden, false);
        draw(container, []);
        assert.deepEqual(calls, [[style, container, locations], [style, container, []]]);
    });
}
