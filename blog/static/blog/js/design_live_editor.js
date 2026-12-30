document.addEventListener('DOMContentLoaded', function () {
    const iframe = document.getElementById('designLivePreviewFrame');
    const reloadBtn = document.getElementById('reloadPreviewBtn');
    const frameWrap = document.getElementById('designLiveFrameWrap');
    const frameShell = document.getElementById('designLiveFrameShell') || document.querySelector('.live-editor-frame-shell');
    const defaults = window.designLiveEditorDefaults || {};
    const config = window.designLiveEditorConfig || {};
    const titleData = document.getElementById('editorSimpleTitles');
    const simpleTitles = titleData && JSON.parse(titleData.textContent);
    const headerInput = document.getElementById('editor_header_background_color_1');

    function changedHeader() {
        return headerInput && headerInput.value !== headerInput.defaultValue.toLowerCase();
    }

    const tabButtons = document.querySelectorAll('[data-editor-tab]');
    const tabPanels = document.querySelectorAll('[data-editor-panel]');
    const uploadInput = document.querySelector('[data-live-background-upload]');
    const uploadPreview = document.getElementById('liveEditorUploadPreview');
    const systemImagePreview = document.getElementById('liveEditorSystemImagePreview');

    const highlightMap = {
        'blog-title': '.blog-page-title, .blog-page-title a',
        'post-title': '.blog-post-entry h4, .blog-post-title, .photo-post-heading',
        'box-title': '.calendar-title, .archive-title, .sidebar-box-title, .blog-box-title',
        'post-date': '.blog-date-shell',
        'outer-background': 'body',
        'header-background': '.blog-header-main--simple',
        'content-background': '.blog-post-entry',
        'box-background': '.calendar-box, .archive-box, .sidebar-box, .live-analytics-widget, .sidebar-box--simple'
    };

    // Match .live-editor-frame even when a temporary scrollbar narrows the document.
    const desktopPreviewWidth = 1360;
    let previewNaturalWidth = desktopPreviewWidth;
    let previewNaturalHeight = 720;
    let uploadedImageDataUrl = config.currentUploadImageUrl || '';

    function getIframeDocument() {
        try {
            return iframe && iframe.contentDocument ? iframe.contentDocument : null;
        } catch (error) {
            return null;
        }
    }

    function updatePreviewScale() {
        if (!iframe || !frameWrap || !frameShell) return;

        const availableWidth = Math.max(frameWrap.clientWidth - 20, 1);
        const scale = Math.min(1, availableWidth / previewNaturalWidth);

        iframe.style.transformOrigin = 'top left';
        iframe.style.transform = `scale(${scale})`;
        frameShell.style.width = Math.floor(previewNaturalWidth * scale) + 'px';
        frameShell.style.height = Math.round(previewNaturalHeight * scale) + 'px';
        frameWrap.style.overflowX = 'auto';
    }

    function resizeIframe() {
        const doc = getIframeDocument();
        if (!doc || !iframe) return;

        const body = doc.body;
        const html = doc.documentElement;
        const scrolling = doc.scrollingElement || html || body;

        const mobilePreview = window.matchMedia('(max-width: 575.98px)').matches;
        let width = mobilePreview ? 320 : Math.max(
            desktopPreviewWidth,
            scrolling ? scrolling.scrollWidth : 0,
            body ? body.scrollWidth : 0,
            html ? html.scrollWidth : 0,
            body ? body.offsetWidth : 0,
            html ? html.offsetWidth : 0
        );

        iframe.style.width = width + 'px';
        if (!mobilePreview) {
            width = Math.max(width, scrolling ? scrolling.scrollWidth : 0,
                body ? body.scrollWidth : 0, html ? html.scrollWidth : 0);
        }

        const height = Math.max(
            scrolling ? scrolling.scrollHeight : 0,
            body ? body.scrollHeight : 0,
            html ? html.scrollHeight : 0,
            body ? body.offsetHeight : 0,
            html ? html.offsetHeight : 0,
            100
        );

        previewNaturalWidth = width;
        previewNaturalHeight = height + 2;

        iframe.style.width = previewNaturalWidth + 'px';
        iframe.style.height = previewNaturalHeight + 'px';

        updatePreviewScale();
    }

    function ensureEditorStyle(doc) {
        if (!doc) return;
        let styleTag = doc.getElementById('design-live-editor-style');
        if (!styleTag) {
            styleTag = doc.createElement('style');
            styleTag.id = 'design-live-editor-style';
            doc.head.appendChild(styleTag);
        }
        styleTag.textContent = `
            .design-live-highlight-target {
                outline: 2px solid rgba(124, 58, 237, 0.55) !important;
                box-shadow: 0 0 0 6px rgba(124, 58, 237, 0.14) !important;
                border-radius: 10px !important;
                transition: box-shadow .16s ease, outline-color .16s ease;
            }
        `;

        let dynamicTag = doc.getElementById('design-live-editor-dynamic-style');
        if (!dynamicTag) {
            dynamicTag = doc.createElement('style');
            dynamicTag.id = 'design-live-editor-dynamic-style';
            doc.head.appendChild(dynamicTag);
        }
    }

    function getSelectedFontStack(selectName) {
        const select = document.querySelector(`[name="${selectName}"]`);
        if (!select) return '';
        const option = select.options[select.selectedIndex];
        return option ? option.dataset.fontStack || '' : '';
    }

    function withImportant(css) {
        return css.replace(/;/g, ' !important;');
    }

    function updateSystemImagePreview() {
        if (!systemImagePreview) return;
        const mode = (document.querySelector('[name="outer_background_mode"]') || {}).value || 'color';
        const imageKey = (document.querySelector('[name="outer_background_image"]') || {}).value || '';
        const imageUrl = (config.systemImageAssets || {})[imageKey] || '';

        if (mode === 'system_image' && imageUrl) {
            systemImagePreview.src = imageUrl;
            systemImagePreview.style.display = 'block';
        } else {
            systemImagePreview.style.display = 'none';
        }
    }

    function getPatternCss(patternKey, color) {
        const safeColor = color || '#efe4c9';
        const assets = config.patternAssets || {};
        const cssMap = {
            dots: `background-color:${safeColor};background-image:radial-gradient(rgba(255,255,255,0.58) 1.2px, transparent 1.2px);background-size:16px 16px;background-repeat:repeat;background-position:center;`,
            grid: `background-color:${safeColor};background-image:linear-gradient(rgba(255,255,255,0.34) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.34) 1px, transparent 1px);background-size:18px 18px;background-repeat:repeat;background-position:center;`,
            hearts: `background-color:${safeColor};background-image:url('${assets.hearts || ''}');background-size:120px 120px;background-repeat:repeat;background-position:center;`,
            flowers: `background-color:${safeColor};background-image:url('${assets.flowers || ''}');background-size:130px 130px;background-repeat:repeat;background-position:center;`,
            pencils: `background-color:${safeColor};background-image:url('${assets.pencils || ''}');background-size:150px 120px;background-repeat:repeat;background-position:center;`,
            paws: `background-color:${safeColor};background-image:url('${assets.paws || ''}');background-size:145px 120px;background-repeat:repeat;background-position:center;`,
            stars: `background-color:${safeColor};background-image:url('${assets.stars || ''}');background-size:135px 135px;background-repeat:repeat;background-position:center;`,
            music: `background-color:${safeColor};background-image:url('${assets.music || ''}');background-size:160px 120px;background-repeat:repeat;background-position:center;`,
            butterflies: `background-color:${safeColor};background-image:url('${assets.butterflies || ''}');background-size:155px 130px;background-repeat:repeat;background-position:center;`,
            books: `background-color:${safeColor};background-image:url('${assets.books || ''}');background-size:165px 138px;background-repeat:repeat;background-position:center;`,
            clouds: `background-color:${safeColor};background-image:url('${assets.clouds || ''}');background-size:180px 130px;background-repeat:repeat;background-position:center;`,
            bows: `background-color:${safeColor};background-image:url('${assets.bows || ''}');background-size:155px 138px;background-repeat:repeat;background-position:center;`,
            paper: `background-color:${safeColor};background-image:linear-gradient(180deg, rgba(255,255,255,0.14), rgba(255,255,255,0.06)), repeating-linear-gradient(135deg, rgba(255,255,255,0.12) 0px, rgba(255,255,255,0.12) 10px, rgba(0,0,0,0.03) 10px, rgba(0,0,0,0.03) 20px);background-size:auto;background-repeat:repeat;background-position:center;`
        };
        return withImportant(cssMap[patternKey] || cssMap.paper);
    }

    function updateModeBlocks() {
        const modeSelect = document.querySelector('[data-live-background-mode]');
        const mode = modeSelect ? modeSelect.value : '';
        document.querySelectorAll('[data-mode-panel]').forEach(function (panel) {
            panel.hidden = panel.dataset.modePanel !== mode;
        });
    }

    function readerPreviewCss(color) {
        const panel = document.getElementById('editorDefaultDateStyle');
        const sheet = document.getElementById('editorReaderStyle');
        const input = document.getElementById('editor_content_background_color');
        if (!simpleTitles || !panel || !sheet || !input || color === input.defaultValue.toLowerCase()) return '';

        const retro = config.activeTemplate === 'simple_retro';
        const { body, accent, premium } = previewSurfacePalette(color, panel.dataset);
        const link = accent(retro ? '#2f6870' : '#3d6d86');
        const factory = color === panel.dataset.defaultSurface && panel.dataset.body === panel.dataset.defaultBody;
        // A factory page has no custom reader rules until the user edits its paper.
        return `
            ${factory ? '' : sheet.content.textContent}
            html body .blog-main-layout-row {
                --simple-name-gradient: ${premium === 'solid' ? 'none' : 'var(--simple-name-' + premium + ')'};
                --simple-name-fill: ${premium === 'solid' ? 'currentColor' : 'transparent'};
                --simple-crown: ${premium === 'light' ? '#ffedac' : premium === 'dark' ? '#835000' : 'currentColor'};
            }
            html body .blog-main-layout-row--simple-retro {
                background-color: ${color};
                --retro-profile-ink: ${body};
                --retro-profile-link: ${link};
            }
            html body .blog-main-layout-row .blog-post-entry {
                --bp-reader-ink: ${body};
                --bp-reader-bg: ${color};
                --bp-reader-accent: ${link};
            }
            .blog-post-entry .blog-rich-content { color: ${body}; }
            .blog-post-entry .blog-rich-content a[href] { color: ${link}; }
        `;
    }

    function updateBackgroundPreview() {
        if (!config.supportsBackgroundEditor) return;
        const doc = getIframeDocument();
        if (!doc) return;
        ensureEditorStyle(doc);

        const dynamicTag = doc.getElementById('design-live-editor-dynamic-style');
        if (!dynamicTag) return;

        const mode = (document.querySelector('[name="outer_background_mode"]') || {}).value || 'color';
        const color1 = (document.querySelector('[name="outer_background_color_1"]') || {}).value || '#efe4c9';
        const color2 = (document.querySelector('[name="outer_background_color_2"]') || {}).value || '#e1d0ac';
        const gradientDirection = (document.querySelector('[name="outer_background_gradient_direction"]') || {}).value || 'to bottom';
        const pattern = (document.querySelector('[name="outer_background_pattern"]') || {}).value || 'paper';
        const systemImage = (document.querySelector('[name="outer_background_image"]') || {}).value || '';
        // Leave the saved gradient intact until the header swatch changes.
        let headerCss = '';
        if (changedHeader()) {
            const color = headerInput.value;
            if (config.activeTemplate === 'simple_retro') {
                headerCss = `--preview-header-1:${color}; --preview-header-2:${color};`;
            } else if (config.activeTemplate === 'simple_pattern') {
                headerCss = `background:${color} !important;`;
            } else {
                headerCss = `--preview-header-1:${color};`;
            }
        }
        const contentColor = (document.querySelector('[name="content_background_color"]') || {}).value || '#fffefb';
        const boxColor = (document.querySelector('[name="box_background_color"]') || {}).value || '#fffefb';
        const systemImageUrl = (config.systemImageAssets || {})[systemImage] || '';
        const imageUrl = uploadedImageDataUrl || systemImageUrl;
        const activeTemplate = config.activeTemplate || '';

        let bodyCss = '';
        let beforeCss = '';
        let afterCss = '';

        if (activeTemplate === 'simple_image') {
            if ((mode === 'system_image' || mode === 'upload_image') && imageUrl) {
                bodyCss = `background:${color1} !important; position:relative !important; min-height:100vh !important; overflow-x:hidden !important;`;
                beforeCss = `inset:0 !important; background-color:${color1} !important; background-image:url('${imageUrl}') !important; background-repeat:no-repeat !important; background-position:center center !important; background-size:cover !important; filter:blur(22px) saturate(1.02) !important; transform:scale(1.06) !important; opacity:0.16 !important;`;
                afterCss = `top:52px !important; left:0 !important; right:0 !important; height:clamp(240px, 31vw, 360px) !important; inset:auto !important; background-color:transparent !important; background-image:url('${imageUrl}') !important; background-repeat:no-repeat !important; background-position:center top !important; background-size:auto 100% !important; opacity:0.96 !important; -webkit-mask-image:linear-gradient(to bottom, rgba(0,0,0,1) 0%, rgba(0,0,0,1) 78%, rgba(0,0,0,0) 100%) !important; mask-image:linear-gradient(to bottom, rgba(0,0,0,1) 0%, rgba(0,0,0,1) 78%, rgba(0,0,0,0) 100%) !important;`;
            } else {
                bodyCss = `background:${color1} !important; position:relative !important; min-height:100vh !important; overflow-x:hidden !important;`;
                beforeCss = 'background-image:none !important; opacity:0 !important;';
                afterCss = 'background-image:none !important; opacity:0 !important;';
            }
        } else if (mode === 'gradient') {
            bodyCss = `background:linear-gradient(${gradientDirection}, ${color1}, ${color2}) !important;`;
        } else if (mode === 'pattern') {
            bodyCss = getPatternCss(pattern, color1);
        } else {
            bodyCss = `background:${color1} !important;`;
        }

        updateSystemImagePreview();

        dynamicTag.textContent = `
            ${readerPreviewCss(contentColor)}
            /* Ink must switch in the same frame as the paper behind the like button. */
            .blog-post-entry .post-actions button.btn-link { transition-property: box-shadow; }
            body { ${bodyCss} }
            body::before { ${beforeCss} }
            body::after { ${afterCss} }
            .blog-header-main--simple { ${headerCss} }
            .blog-post-entry { background:${contentColor} !important; }
            .calendar-box,
            .archive-box,
            .sidebar-box,
            .live-analytics-widget,
            .sidebar-box--simple { background:${boxColor} !important; }
        `;

        resizeIframe();
    }

    function updateSimplePanels(doc, panel, title) {
        const input = document.getElementById('editor_box_background_color');
        if (!input) return;
        const surface = input.value;
        const { choose, premium } = previewSurfacePalette(surface, { body: panel.dataset.body });
        const month = title === defaults.box.color.toLowerCase() ? choose(title) : title;
        doc.querySelectorAll('.blog-main-layout-row').forEach(row => {
            const style = row.style;
            // The layout row has its own saved caption color below the body.
            style.setProperty('--box-title-color', title);
            style.setProperty('--panel-surface', surface);
            style.setProperty('--panel-text', choose(panel.dataset.body));
            style.setProperty('--panel-link', choose('#3d6274'));
            style.setProperty('--panel-weekday', choose('#675e55'));
            style.setProperty('--panel-month', month);
            style.setProperty('--panel-arrow', surface === panel.dataset.defaultBox ? 'initial' : 'transparent');
            style.setProperty('--panel-name', premium === 'solid' ? 'none' : 'var(--simple-name-' + premium + ')');
            style.setProperty('--panel-name-fill', premium === 'solid' ? 'currentColor' : 'transparent');
            style.setProperty('--panel-crown', premium === 'light' ? '#ffedac' : premium === 'dark' ? '#835000' : 'currentColor');
        });
    }

    function applyTitlePreviewValues() {
    const doc = getIframeDocument();
    if (!doc || !doc.body || !doc.documentElement) return;

    ensureEditorStyle(doc);

    const blogColor = document.querySelector('[name="blog_title_color"]');
    const blogSize = document.querySelector('[name="blog_title_size"]');
    const postColor = document.querySelector('[name="post_title_color"]');
    const postSize = document.querySelector('[name="post_title_size"]');
    const boxColor = document.querySelector('[name="box_title_color"]');
    const boxSize = document.querySelector('[name="box_title_size"]');

    if (!blogColor || !blogSize || !postColor || !postSize || !boxColor || !boxSize) return;

    const blogFont = getSelectedFontStack('blog_title_font') || 'Georgia, "Times New Roman", serif';
    const postFont = getSelectedFontStack('post_title_font') || 'Georgia, "Times New Roman", serif';
    const boxFont = getSelectedFontStack('box_title_font') || 'Georgia, "Times New Roman", serif';

    const blogSizeValue = String(blogSize.value || '54').replace('px', '') + 'px';
    const postSizeValue = String(postSize.value || '32').replace('px', '') + 'px';
    const boxSizeValue = String(boxSize.value || '13').replace('px', '') + 'px';

    // Simple calendars and caption strips may have different backings.
    const retro = config.activeTemplate === 'simple_retro';
    const boxInk = simpleTitles ? 'var(--box-title-color)' : boxColor.value;
    let blogInk = blogColor.value;
    let postInk = postColor.value;
    let commentInk;
    let headerOverride = null;
    if (simpleTitles) {
        let headerSurface = 'transparent';
        if (blogInk === defaults.blog.color.toLowerCase()) {
            headerOverride = simpleTitles.header;
            headerSurface = simpleTitles.header_surface || 'transparent';
            if (changedHeader()) {
                const color = headerInput.value;
                const { choose } = previewSurfacePalette(color, { body: simpleTitles.header_tone });
                headerOverride = choose(blogInk);
                headerSurface = config.activeTemplate === 'simple_retro' || simpleTitles.keep_gradient
                    ? color : 'transparent';
            }
            if (headerOverride) blogInk = headerOverride;
        }
        doc.querySelectorAll('.blog-header-main--simple').forEach(header => {
            header.style.setProperty('--simple-title-surface', headerSurface);
        });
        const surface = document.getElementById('editor_content_background_color');
        const panel = document.getElementById('editorDefaultDateStyle');
        if (surface && panel) {
            const { choose, body } = previewSurfacePalette(surface.value, panel.dataset);
            const paper = surface.value === panel.dataset.defaultSurface;
            if (postInk === defaults.post.color.toLowerCase()) {
                postInk = paper ? simpleTitles.paper : choose(postInk);
            }
            if (retro) {
                const ink = boxColor.value === defaults.box.color.toLowerCase()
                    ? choose(boxColor.value) : boxColor.value;
                doc.querySelectorAll('.blog-main-right-column--simple-retro').forEach(column => {
                    column.classList.toggle('has-custom-paper', !paper);
                    column.style.setProperty('--box-title-color', ink);
                });
            } else {
                updateSimplePanels(doc, panel, boxColor.value);
            }
            // Custom reader surfaces use their body ink independently of the title.
            commentInk = paper && panel.dataset.body === panel.dataset.defaultBody ? postInk : body;
        }
    }

    [doc.documentElement, doc.body].forEach(function (target) {
        target.style.setProperty('--blog-title-font', blogFont);
        target.style.setProperty('--blog-title-color', blogInk);
        target.style.setProperty('--blog-title-size', blogSizeValue);

        target.style.setProperty('--post-title-font', postFont);
        target.style.setProperty('--post-title-color', postInk);
        target.style.setProperty('--post-title-size', postSizeValue);

        target.style.setProperty('--box-title-font', boxFont);
        target.style.setProperty('--box-title-color', boxColor.value);
        target.style.setProperty('--box-title-size', boxSizeValue);
    });

    const postFontInput = document.querySelector('[name="post_title_font"]');
    if (defaults.post && postFontInput) {
        doc.querySelectorAll('.photo-post-heading').forEach(function (heading) {
            heading.classList.toggle('has-custom-font', postFontInput.value !== defaults.post.font);
            heading.classList.toggle('has-custom-size', postSize.value !== defaults.post.size);
            heading.classList.toggle('has-title-panel', postColor.value === defaults.post.color.toLowerCase());
        });
    }

    let runtimeStyle = doc.getElementById('blogplatform-live-title-override-style');

    if (!runtimeStyle) {
        runtimeStyle = doc.createElement('style');
        runtimeStyle.id = 'blogplatform-live-title-override-style';
        doc.head.appendChild(runtimeStyle);
    }

    runtimeStyle.textContent = `
        .blog-page-title,
        .blog-page-title a,
        .blog-page-title .blog-link,
        .blog-header-main .blog-page-title,
        .blog-header-main .blog-page-title a {
            font-family: ${blogFont} !important;
            color: ${blogInk} !important;
            -webkit-text-fill-color: ${blogInk} !important;
            font-size: ${blogSizeValue} !important;
        }

        .blog-page-subtitle {
            color: ${blogInk} !important;
            -webkit-text-fill-color: ${blogInk} !important;
        }

        .blog-post-entry h1,
        .blog-post-entry h2,
        .blog-post-entry h3,
        .blog-post-entry h4,
        .blog-post-entry h5,
        .blog-post-entry h6,
        .blog-post-entry h1 a,
        .blog-post-entry h2 a,
        .blog-post-entry h3 a,
        .blog-post-entry h4 a,
        .blog-post-entry h5 a,
        .blog-post-entry h6 a,
        .blog-post-title,
        .blog-post-title a,
        .post-title,
        .post-title a,
        .jus-post h4,
        .jus-post h4 a,
        .jus-post .blog-post-title,
        .mj-post h4,
        .mj-post h4 a,
        .mj-post .blog-post-title,
        .magazin-post-entry h4,
        .magazin-post-entry h4 a,
        .magazin-post-entry .blog-post-title {
            font-family: ${postFont} !important;
            color: ${postInk} !important;
            -webkit-text-fill-color: ${postInk} !important;
            font-size: ${postSizeValue} !important;
        }

        .calendar-title,
        .archive-title,
        .sidebar-box-title,
        .blog-box-title,
        .box-title,
        .user-box-title,
        .live-analytics-widget .small.fw-semibold {
            font-family: ${boxFont} !important;
            color: ${boxInk} !important;
            -webkit-text-fill-color: ${boxInk} !important;
            font-size: ${boxSizeValue} !important;
        }
    `;

    
  // BLOGPLATFORM_DIRECT_TITLE_STYLE_START
  function applyDirectLiveStyle(selector, styles) {
    doc.querySelectorAll(selector).forEach(function (element) {
      // Calendar arrows have their own font size on the published blog.
      if (simpleTitles && element.classList.contains('calendar-month-nav-link')) return;
      Object.keys(styles).forEach(function (property) {
        element.style.setProperty(property, styles[property], 'important');
      });
    });
  }

  applyDirectLiveStyle(
    '.blog-page-title, .blog-page-title *, .blog-page-title a, .blog-page-title a *, .blog-page-title .blog-link, .blog-page-title .blog-link *, .blog-header-main .blog-page-title, .blog-header-main .blog-page-title *, .blog-header-main .blog-page-title a, .blog-header-main .blog-page-title a *',
    {
      'font-family': blogFont,
      'color': blogInk,
      '-webkit-text-fill-color': blogInk,
      'font-size': blogSizeValue
    }
  );

  applyDirectLiveStyle(
    '.blog-page-subtitle, .blog-page-subtitle *, .blog-subtitle, .blog-subtitle *',
    {
      'color': blogInk,
      '-webkit-text-fill-color': blogInk
    }
  );

  applyDirectLiveStyle(
    '.blog-post-entry h1, .blog-post-entry h1 *, .blog-post-entry h2, .blog-post-entry h2 *, .blog-post-entry h3, .blog-post-entry h3 *, .blog-post-entry h4, .blog-post-entry h4 *, .blog-post-entry h5, .blog-post-entry h5 *, .blog-post-entry h6, .blog-post-entry h6 *, .blog-post-entry h1 a, .blog-post-entry h1 a *, .blog-post-entry h2 a, .blog-post-entry h2 a *, .blog-post-entry h3 a, .blog-post-entry h3 a *, .blog-post-entry h4 a, .blog-post-entry h4 a *, .blog-post-entry h5 a, .blog-post-entry h5 a *, .blog-post-entry h6 a, .blog-post-entry h6 a *, .blog-post-title, .blog-post-title *, .blog-post-title a, .blog-post-title a *, .post-title, .post-title *, .post-title a, .post-title a *, .jus-post h4, .jus-post h4 *, .jus-post h4 a, .jus-post h4 a *, .jus-post .blog-post-title, .jus-post .blog-post-title *, .mj-post h4, .mj-post h4 *, .mj-post h4 a, .mj-post h4 a *, .mj-post .blog-post-title, .mj-post .blog-post-title *, .magazin-post-entry h4, .magazin-post-entry h4 *, .magazin-post-entry h4 a, .magazin-post-entry h4 a *, .magazin-post-entry .blog-post-title, .magazin-post-entry .blog-post-title *',
    {
      'font-family': postFont,
      'color': postInk,
      '-webkit-text-fill-color': postInk,
      'font-size': postSizeValue
    }
  );

  applyDirectLiveStyle(
    '.calendar-title, .calendar-title *, .archive-title, .archive-title *, .sidebar-box-title, .sidebar-box-title *, .blog-box-title, .blog-box-title *, .box-title, .box-title *, .user-box-title, .user-box-title *, .live-analytics-widget .small.fw-semibold, .live-analytics-widget .small.fw-semibold *',
    {
      'font-family': boxFont,
      'color': boxInk,
      '-webkit-text-fill-color': boxInk,
      'font-size': boxSizeValue
    }
  );
  if (simpleTitles) {
    applyDirectLiveStyle('.blog-page-subtitle', { opacity: headerOverride ? '1' : '0.82' });
    if (commentInk) {
      applyDirectLiveStyle('.blog-post-entry [id^="comments-"] > h6', {
        'color': commentInk,
        '-webkit-text-fill-color': commentInk
      });
    }
  }
  // BLOGPLATFORM_DIRECT_TITLE_STYLE_END

resizeIframe();
}

    function updateDateEditorMode() {
        const effectSelect = document.querySelector('[name="post_date_effect"]');
        const secondaryWrap = document.querySelector('[data-date-secondary-wrap]');
        const color1Label = document.getElementById('postDateColor1Label');
        if (!effectSelect) return;

        const effect = effectSelect.value || 'solid';
        const usesTwoColors = effect !== 'solid';
        if (secondaryWrap) {
            secondaryWrap.hidden = !usesTwoColors;
        }
        if (color1Label) {
            color1Label.textContent = usesTwoColors ? 'Prva boja' : 'Boja';
        }
    }

    // Match the published date and title ink on Simple cards while the background is still unsaved.
    function previewSurfacePalette(surface, palette, tint = surface, amount = 0) {
        const channels = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
        const luminance = rgb => rgb.reduce((sum, channel, i) => {
            const c = channel / 255;
            const linear = c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
            return sum + linear * [0.2126, 0.7152, 0.0722][i];
        }, 0.05);
        const base = channels(surface);
        const accent = channels(tint);
        const background = luminance(base);
        const backing = luminance(base.map((c, i) => Math.round(c + (accent[i] - c) * amount)));
        const readable = (ink, on, threshold) => {
            if (!/^#[0-9a-f]{6}$/i.test(ink)) return false;
            const text = luminance(channels(ink));
            return Math.max(text, on) / Math.min(text, on) >= threshold;
        };
        const fallback = on => on / 0.05 >= 1.05 / on ? '#000000' : '#ffffff';
        let body = palette.body;
        if (surface === palette.defaultSurface && !readable(body, background, 4.5)) {
            body = palette.defaultBody;
        }
        if (!readable(body, background, 4.5)) body = fallback(background);
        const choose = preferred =>
            [preferred, body].find(ink => readable(ink, backing, 4.57)) || fallback(backing);
        const accentInk = preferred => readable(preferred, background, 4.5) ? preferred : body;
        const premium = background / luminance(channels('#835000')) >= 4.5 ? 'dark'
            : luminance(channels('#f1e2ac')) / background >= 4.5 ? 'light' : 'solid';
        return { choose, body, accent: accentInk, premium };
    }

    function defaultDateStyle(doc, style, effect, color1, color2) {
        const panel = document.getElementById('editorDefaultDateStyle');
        const date = defaults.date;
        if (!panel || !date || style !== date.style || effect !== date.effect ||
            color1 !== date.color1.toLowerCase() || color2 !== date.color2.toLowerCase()) return '';

        let { day, text } = panel.dataset;
        const input = document.getElementById('editor_content_background_color');
        if (config.supportsBackgroundEditor && input) {
            // Simple Pattern and Image tint the whole card. Retro is inline.
            const { choose } = previewSurfacePalette(input.value, panel.dataset, color2, style === 'card' ? 0.12 : 0);
            [day, text] = [choose(day), choose(text)];
        }
        doc.documentElement.style.setProperty('--preview-date-day', day);
        doc.documentElement.style.setProperty('--preview-date-text', text);
        return panel.content.textContent;
    }

    function applyDatePreviewValues() {
    const doc = getIframeDocument();
    if (!doc || !doc.body || !doc.documentElement) return;

    const styleInput = document.querySelector('[name="post_date_style"]');
    const effectInput = document.querySelector('[name="post_date_effect"]');
    const color1Input = document.querySelector('[name="post_date_color_1"]');
    const color2Input = document.querySelector('[name="post_date_color_2"]');
    const sizeInput = document.querySelector('[name="post_date_size"]');

    if (!styleInput || !effectInput || !color1Input || !sizeInput) return;

    const style = styleInput.value || 'classic_vertical';
    const effect = effectInput.value || 'solid';
    const color1 = color1Input.value || '#d97706';
    const color2 = color2Input && color2Input.value ? color2Input.value : color1;
    const size = sizeInput.value || '100';

    [doc.documentElement, doc.body].forEach(function (target) {
        target.style.setProperty('--post-date-color', color1);
        target.style.setProperty('--post-date-color-1', color1);
        target.style.setProperty('--post-date-color-2', color2);
        target.style.setProperty('--post-date-scale', size);
        target.style.setProperty('--post-date-style', style);
        target.style.setProperty('--post-date-effect', effect);
    });

    doc.querySelectorAll('.blog-date-shell').forEach(function (element) {
        Array.from(element.classList).forEach(function (className) {
            if (className.indexOf('blog-date-style-') === 0 || className.indexOf('blog-date-effect-') === 0) {
                element.classList.remove(className);
            }
        });

        element.classList.add('blog-date-style-' + style);
        element.classList.add('blog-date-effect-' + effect);
        element.setAttribute('data-date-style', style);
        element.setAttribute('data-date-effect', effect);
    });

    let runtimeStyle = doc.getElementById('blogplatform-live-date-override-style');

    if (!runtimeStyle) {
        runtimeStyle = doc.createElement('style');
        runtimeStyle.id = 'blogplatform-live-date-override-style';
        doc.head.appendChild(runtimeStyle);
    }

    runtimeStyle.textContent = defaultDateStyle(doc, style, effect, color1, color2) || `
        .blog-date-day,
        .blog-date-month,
        .blog-date-year,
        .blog-date-inline,
        .post-date,
        .post-date-display {
            color: ${color1} !important;
            -webkit-text-fill-color: ${color1} !important;
        }
    `;

    

updateDateEditorMode();
    resizeIframe();
}

    function applyPreviewValues() {
        applyTitlePreviewValues();
        applyDatePreviewValues();
        updateModeBlocks();
        updateBackgroundPreview();
    }

    function clearHighlights() {
        const doc = getIframeDocument();
        if (!doc) return;
        doc.querySelectorAll('.design-live-highlight-target').forEach(function (element) {
            element.classList.remove('design-live-highlight-target');
        });
    }

    function setHighlight(targetKey) {
        clearHighlights();
        const doc = getIframeDocument();
        if (!doc) return;
        const selector = highlightMap[targetKey];
        if (!selector) return;
        doc.querySelectorAll(selector).forEach(function (element) {
            element.classList.add('design-live-highlight-target');
        });
    }

    function activateTab(tabKey, syncUrl) {
        const finalTab = tabKey === 'pozadine' && !config.supportsBackgroundEditor ? 'naslovi' : tabKey;
        tabButtons.forEach(function (button) {
            button.classList.toggle('is-active', button.dataset.editorTab === finalTab);
        });
        tabPanels.forEach(function (panel) {
            panel.hidden = panel.dataset.editorPanel !== finalTab;
        });
        document.body.dataset.editorSection = finalTab;
        if (syncUrl && window.history && window.history.replaceState) {
            const url = new URL(window.location.href);
            url.searchParams.set('section', finalTab);
            window.history.replaceState({}, '', url.toString());
        }
    }

    tabButtons.forEach(function (button) {
        button.addEventListener('click', function () {
            if (button.disabled) return;
            activateTab(button.dataset.editorTab, true);
        });
    });

    document.querySelectorAll('.editor-card[data-highlight-target]').forEach(function (card) {
        card.addEventListener('mouseenter', function () {
            card.classList.add('is-hovered');
            setHighlight(card.dataset.highlightTarget);
        });
        card.addEventListener('mouseleave', function () {
            card.classList.remove('is-hovered');
            clearHighlights();
        });
    });

    document.querySelectorAll('[data-size-range]').forEach(function (rangeInput) {
        const inputName = rangeInput.dataset.sizeRange;
        const numberInput = document.querySelector(`[data-size-input="${inputName}"]`);
        if (!numberInput) return;
        rangeInput.addEventListener('input', function () {
            numberInput.value = rangeInput.value;
            if (inputName === 'post_date_size') {
                applyDatePreviewValues();
            } else {
                applyTitlePreviewValues();
            }
        });
        numberInput.addEventListener('input', function () {
            rangeInput.value = numberInput.value;
            if (inputName === 'post_date_size') {
                applyDatePreviewValues();
            } else {
                applyTitlePreviewValues();
            }
        });
    });

    document.querySelectorAll('[data-live-font], [data-live-color], [data-live-size]').forEach(function (input) {
        input.addEventListener('input', applyTitlePreviewValues);
        input.addEventListener('change', applyTitlePreviewValues);
    });

    document.querySelectorAll('[data-live-date-style], [data-live-date-effect], [data-live-date-color], [data-live-date-size]').forEach(function (input) {
        input.addEventListener('input', applyDatePreviewValues);
        input.addEventListener('change', applyDatePreviewValues);
    });

    document.querySelectorAll('[data-live-background-mode], [data-live-background-color], [data-live-background-select]').forEach(function (input) {
        function refreshBackground() {
            updateModeBlocks();
            updateBackgroundPreview();
            if (input === headerInput || input.name === 'content_background_color' ||
                (simpleTitles && input.name === 'box_background_color')) applyTitlePreviewValues();
            if (input.name === 'content_background_color') applyDatePreviewValues();
        }
        input.addEventListener('input', refreshBackground);
        input.addEventListener('change', refreshBackground);
    });

    if (uploadInput) {
        uploadInput.addEventListener('change', function () {
            const file = uploadInput.files && uploadInput.files[0];
            if (!file) {
                uploadedImageDataUrl = config.currentUploadImageUrl || '';
                updateBackgroundPreview();
                return;
            }
            const reader = new FileReader();
            reader.onload = function (event) {
                uploadedImageDataUrl = event.target && event.target.result ? event.target.result : '';
                if (uploadPreview) {
                    uploadPreview.src = uploadedImageDataUrl;
                    uploadPreview.style.display = uploadedImageDataUrl ? 'block' : 'none';
                }
                const modeSelect = document.querySelector('[data-live-background-mode]');
                if (modeSelect) {
                    modeSelect.value = 'upload_image';
                    updateModeBlocks();
                }
                updateBackgroundPreview();
            };
            reader.readAsDataURL(file);
        });
    }

    document.querySelectorAll('[data-reset-card]').forEach(function (button) {
        button.addEventListener('click', function () {
            const target = button.dataset.resetCard;
            const group = defaults[target];
            if (!group) return;
            const fieldMap = {
                blog: { font: 'blog_title_font', color: 'blog_title_color', size: 'blog_title_size' },
                post: { font: 'post_title_font', color: 'post_title_color', size: 'post_title_size' },
                box: { font: 'box_title_font', color: 'box_title_color', size: 'box_title_size' },
                date: { style: 'post_date_style', effect: 'post_date_effect', color1: 'post_date_color_1', color2: 'post_date_color_2', size: 'post_date_size' }
            };
            const fields = fieldMap[target];
            if (!fields) return;
            if (target === 'date') {
                const styleSelect = document.querySelector(`[name="${fields.style}"]`);
                const effectSelect = document.querySelector(`[name="${fields.effect}"]`);
                const color1Input = document.querySelector(`[name="${fields.color1}"]`);
                const color2Input = document.querySelector(`[name="${fields.color2}"]`);
                const sizeInput = document.querySelector(`[name="${fields.size}"]`);
                const sizeRange = document.querySelector(`[data-size-range="${fields.size}"]`);
                if (styleSelect) styleSelect.value = group.style;
                if (effectSelect) effectSelect.value = group.effect;
                if (color1Input) color1Input.value = group.color1;
                if (color2Input) color2Input.value = group.color2;
                if (sizeInput) sizeInput.value = group.size;
                if (sizeRange) sizeRange.value = group.size;
                applyDatePreviewValues();
                return;
            }
            const fontSelect = document.querySelector(`[name="${fields.font}"]`);
            const colorInput = document.querySelector(`[name="${fields.color}"]`);
            const sizeInput = document.querySelector(`[name="${fields.size}"]`);
            const sizeRange = document.querySelector(`[data-size-range="${fields.size}"]`);
            if (fontSelect) fontSelect.value = group.font;
            if (colorInput) colorInput.value = group.color;
            if (sizeInput) sizeInput.value = group.size;
            if (sizeRange) sizeRange.value = group.size;
            applyTitlePreviewValues();
        });
    });

    if (reloadBtn && iframe) {
        reloadBtn.addEventListener('click', function () {
            iframe.contentWindow.location.reload();
            setTimeout(function () {
                applyPreviewValues();
                resizeIframe();
                updatePreviewScale();
            }, 180);
            setTimeout(function () {
                applyPreviewValues();
                resizeIframe();
                updatePreviewScale();
            }, 800);
        });
    }

    if (iframe) {
        iframe.addEventListener('load', function () {
            applyPreviewValues();
            resizeIframe();
            const doc = getIframeDocument();
            if (!doc || !doc.body) return;
            const observer = new MutationObserver(function () {
                resizeIframe();
            });
            observer.observe(doc.body, {
                childList: true,
                subtree: true,
                attributes: true
            });
            setTimeout(resizeIframe, 180);
            setTimeout(resizeIframe, 700);
        });
    }

    window.addEventListener('resize', function () {
        resizeIframe();
        updatePreviewScale();
    });

    activateTab(config.activeSection || 'naslovi', false);
    updateModeBlocks();
    updateDateEditorMode();
    setTimeout(function () {
        applyPreviewValues();
        resizeIframe();
        updatePreviewScale();
    }, 120);
});
