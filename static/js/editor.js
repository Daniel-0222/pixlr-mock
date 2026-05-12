/**
 * Pixlr Mock - Editor JavaScript
 * Handles tool selection, menus, canvas interactions, layers, and editor simulation
 */

document.addEventListener('DOMContentLoaded', function () {

    // ---- State ----
    const state = {
        activeTool: 'move',
        zoom: 100,
        brushSize: 10,
        opacity: 100,
        color: '#ffffff',
        layers: [
            { id: 1, name: 'Background', visible: true, locked: true, opacity: 100, blendMode: 'normal' }
        ],
        activeLayer: 1,
        history: ['New Document'],
        historyIndex: 0,
    };

    // ---- Tool Selection ----
    const toolButtons = document.querySelectorAll('.tool-btn');
    toolButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            toolButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            state.activeTool = btn.dataset.tool;
            updateToolOptions();
            addHistory('Tool: ' + btn.title.split(' (')[0]);
        });
    });

    function updateToolOptions() {
        // Update tool options bar based on active tool
        const optionsBar = document.getElementById('toolOptionsBar');
        if (!optionsBar) return;
        // Different tools show different option groups - for now just show all
    }

    // ---- Tool Option Controls ----
    const toolSize = document.getElementById('toolSize');
    const toolSizeValue = document.getElementById('toolSizeValue');
    if (toolSize && toolSizeValue) {
        toolSize.addEventListener('input', () => {
            state.brushSize = toolSize.value;
            toolSizeValue.textContent = toolSize.value + 'px';
        });
    }

    const toolOpacity = document.getElementById('toolOpacity');
    const toolOpacityValue = document.getElementById('toolOpacityValue');
    if (toolOpacity && toolOpacityValue) {
        toolOpacity.addEventListener('input', () => {
            state.opacity = toolOpacity.value;
            toolOpacityValue.textContent = toolOpacity.value + '%';
        });
    }

    const toolHardness = document.getElementById('toolHardness');
    const toolHardnessValue = document.getElementById('toolHardnessValue');
    if (toolHardness && toolHardnessValue) {
        toolHardness.addEventListener('input', () => {
            toolHardnessValue.textContent = toolHardness.value + '%';
        });
    }

    const toolColor = document.getElementById('toolColor');
    if (toolColor) {
        toolColor.addEventListener('input', () => {
            state.color = toolColor.value;
            const fgSwatch = document.getElementById('colorFg');
            if (fgSwatch) fgSwatch.style.background = toolColor.value;
        });
    }

    // ---- Menu System ----
    const menuItems = document.querySelectorAll('.editor-menu-item');
    let activeMenu = null;

    menuItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.stopPropagation();
            const menuId = 'menu-' + item.dataset.menu;
            const menu = document.getElementById(menuId);

            // Close any open menu
            closeAllMenus();

            if (menu && activeMenu !== menuId) {
                // Position the menu
                const rect = item.getBoundingClientRect();
                menu.style.left = rect.left + 'px';
                menu.style.top = '40px';
                menu.style.display = 'block';
                item.classList.add('active');
                activeMenu = menuId;
            } else {
                activeMenu = null;
            }
        });

        // Hover to switch menus when one is open
        item.addEventListener('mouseenter', () => {
            if (activeMenu) {
                closeAllMenus();
                const menuId = 'menu-' + item.dataset.menu;
                const menu = document.getElementById(menuId);
                if (menu) {
                    const rect = item.getBoundingClientRect();
                    menu.style.left = rect.left + 'px';
                    menu.style.top = '40px';
                    menu.style.display = 'block';
                    item.classList.add('active');
                    activeMenu = menuId;
                }
            }
        });
    });

    function closeAllMenus() {
        document.querySelectorAll('.editor-dropdown-menu').forEach(m => {
            m.style.display = 'none';
        });
        menuItems.forEach(i => i.classList.remove('active'));
        activeMenu = null;
    }

    // Close menus on click outside
    document.addEventListener('click', () => {
        closeAllMenus();
    });

    // Menu item actions
    document.querySelectorAll('.editor-dropdown-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.stopPropagation();
            const action = item.dataset.action;
            handleMenuAction(action);
            closeAllMenus();
        });
    });

    function handleMenuAction(action) {
        switch (action) {
            case 'new':
                if (confirm('Create a new image? Unsaved changes will be lost.')) {
                    addHistory('New Document');
                }
                break;
            case 'save':
                saveProject();
                break;
            case 'export-png':
            case 'export-jpg':
                alert('Export functionality simulated. In production, this would download the image.');
                addHistory('Export ' + action.split('-')[1].toUpperCase());
                break;
            case 'undo':
                undo();
                break;
            case 'redo':
                redo();
                break;
            case 'zoom-in':
                zoomIn();
                break;
            case 'zoom-out':
                zoomOut();
                break;
            case 'zoom-fit':
                zoomFit();
                break;
            case 'zoom-100':
                setZoom(100);
                break;
            case 'rotate-cw':
                addHistory('Rotate 90 CW');
                break;
            case 'rotate-ccw':
                addHistory('Rotate 90 CCW');
                break;
            case 'flip-h':
                addHistory('Flip Horizontal');
                break;
            case 'flip-v':
                addHistory('Flip Vertical');
                break;
            case 'new-layer':
                addLayer();
                break;
            case 'duplicate-layer':
                duplicateLayer();
                break;
            case 'delete-layer':
                deleteLayer();
                break;
            case 'toggle-grid':
                toggleGrid();
                break;
            case 'filter-grayscale':
            case 'filter-sepia':
            case 'filter-blur':
            case 'filter-sharpen':
            case 'filter-invert':
            case 'filter-noise':
            case 'filter-vignette':
            case 'filter-pixelate':
            case 'filter-gaussian':
            case 'filter-unsharp':
            case 'filter-denoise':
                addHistory('Filter: ' + action.replace('filter-', ''));
                break;
            default:
                addHistory(action.replace(/-/g, ' '));
        }
    }

    // ---- Zoom Controls ----
    const zoomLevelEl = document.getElementById('zoomLevel');
    const zoomInBtn = document.getElementById('zoomIn');
    const zoomOutBtn = document.getElementById('zoomOut');
    const zoomFitBtn = document.getElementById('zoomFit');

    if (zoomInBtn) zoomInBtn.addEventListener('click', zoomIn);
    if (zoomOutBtn) zoomOutBtn.addEventListener('click', zoomOut);
    if (zoomFitBtn) zoomFitBtn.addEventListener('click', zoomFit);

    function zoomIn() {
        setZoom(Math.min(state.zoom + 25, 500));
    }
    function zoomOut() {
        setZoom(Math.max(state.zoom - 25, 25));
    }
    function zoomFit() {
        setZoom(100);
    }
    function setZoom(level) {
        state.zoom = level;
        if (zoomLevelEl) zoomLevelEl.textContent = level + '%';
        const canvas = document.getElementById('editorCanvas');
        if (canvas) {
            canvas.style.transform = `scale(${level / 100})`;
        }
    }

    // ---- Undo/Redo ----
    const undoBtn = document.getElementById('editorUndo');
    const redoBtn = document.getElementById('editorRedo');
    if (undoBtn) undoBtn.addEventListener('click', undo);
    if (redoBtn) redoBtn.addEventListener('click', redo);

    function undo() {
        if (state.historyIndex > 0) {
            state.historyIndex--;
            updateHistoryUI();
        }
    }
    function redo() {
        if (state.historyIndex < state.history.length - 1) {
            state.historyIndex++;
            updateHistoryUI();
        }
    }

    function addHistory(label) {
        // Remove any redo states
        state.history = state.history.slice(0, state.historyIndex + 1);
        state.history.push(label);
        state.historyIndex = state.history.length - 1;
        updateHistoryUI();
    }

    function updateHistoryUI() {
        const list = document.getElementById('historyList');
        if (!list) return;
        list.innerHTML = '';
        state.history.forEach((item, i) => {
            const el = document.createElement('div');
            el.className = 'history-item' + (i === state.historyIndex ? ' active' : '');
            el.innerHTML = `<span class="history-icon"><svg width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="2" width="8" height="8" rx="1"/></svg></span><span class="history-label">${item}</span>`;
            el.addEventListener('click', () => {
                state.historyIndex = i;
                updateHistoryUI();
            });
            list.appendChild(el);
        });
        // Scroll to bottom
        list.scrollTop = list.scrollHeight;
    }

    // ---- Layer Management ----
    const addLayerBtn = document.getElementById('addLayerBtn');
    const deleteLayerBtn = document.getElementById('deleteLayerBtn');
    if (addLayerBtn) addLayerBtn.addEventListener('click', addLayer);
    if (deleteLayerBtn) deleteLayerBtn.addEventListener('click', deleteLayer);

    function addLayer() {
        const newId = Math.max(...state.layers.map(l => l.id)) + 1;
        const layer = {
            id: newId,
            name: 'Layer ' + newId,
            visible: true,
            locked: false,
            opacity: 100,
            blendMode: 'normal',
        };
        state.layers.unshift(layer);
        state.activeLayer = newId;
        updateLayersUI();
        addHistory('New Layer');
    }

    function duplicateLayer() {
        const active = state.layers.find(l => l.id === state.activeLayer);
        if (active) {
            const newId = Math.max(...state.layers.map(l => l.id)) + 1;
            const dup = { ...active, id: newId, name: active.name + ' copy', locked: false };
            const idx = state.layers.indexOf(active);
            state.layers.splice(idx, 0, dup);
            state.activeLayer = newId;
            updateLayersUI();
            addHistory('Duplicate Layer');
        }
    }

    function deleteLayer() {
        if (state.layers.length <= 1) return;
        state.layers = state.layers.filter(l => l.id !== state.activeLayer);
        state.activeLayer = state.layers[0].id;
        updateLayersUI();
        addHistory('Delete Layer');
    }

    function updateLayersUI() {
        const list = document.getElementById('layersList');
        if (!list) return;
        list.innerHTML = '';

        const colors = ['#6366f1', '#ec4899', '#8b5cf6', '#f59e0b', '#10b981', '#3b82f6'];

        state.layers.forEach(layer => {
            const el = document.createElement('div');
            el.className = 'layer-item' + (layer.id === state.activeLayer ? ' active' : '');
            el.dataset.layer = layer.id;
            el.innerHTML = `
                <button class="layer-visibility" title="Toggle visibility">
                    <svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5">
                        ${layer.visible
                            ? '<path d="M1 7s2.5-4 6-4 6 4 6 4-2.5 4-6 4-6-4-6-4z"/><circle cx="7" cy="7" r="2"/>'
                            : '<path d="M1 7s2.5-4 6-4 6 4 6 4"/><path d="M2 2l10 10"/>'}
                    </svg>
                </button>
                <div class="layer-thumbnail" style="background: ${colors[layer.id % colors.length]};"></div>
                <div class="layer-info"><span class="layer-name">${layer.name}</span></div>
                ${layer.locked ? '<div class="layer-lock"><svg width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="6" width="6" height="5" rx="1"/><path d="M4 6V4a2 2 0 014 0v2"/></svg></div>' : ''}
            `;

            // Click to select layer
            el.addEventListener('click', (e) => {
                if (e.target.closest('.layer-visibility')) return;
                state.activeLayer = layer.id;
                updateLayersUI();
            });

            // Toggle visibility
            const visBtn = el.querySelector('.layer-visibility');
            visBtn.addEventListener('click', () => {
                layer.visible = !layer.visible;
                updateLayersUI();
            });

            list.appendChild(el);
        });
    }

    // Layer blend mode and opacity
    const layerBlendMode = document.getElementById('layerBlendMode');
    const layerOpacity = document.getElementById('layerOpacity');
    const layerOpacityValue = document.getElementById('layerOpacityValue');

    if (layerBlendMode) {
        layerBlendMode.addEventListener('change', () => {
            const layer = state.layers.find(l => l.id === state.activeLayer);
            if (layer) {
                layer.blendMode = layerBlendMode.value;
                addHistory('Blend Mode: ' + layerBlendMode.value);
            }
        });
    }

    if (layerOpacity && layerOpacityValue) {
        layerOpacity.addEventListener('input', () => {
            layerOpacityValue.textContent = layerOpacity.value + '%';
            const layer = state.layers.find(l => l.id === state.activeLayer);
            if (layer) layer.opacity = parseInt(layerOpacity.value);
        });
    }

    // ---- Filter Buttons ----
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const filter = btn.dataset.filter;
            applyCanvasFilter(filter);
            if (filter !== 'none') addHistory('Filter: ' + filter);
        });
    });

    function applyCanvasFilter(filter) {
        const canvas = document.getElementById('editorCanvas');
        if (!canvas) return;
        switch (filter) {
            case 'none': canvas.style.filter = ''; break;
            case 'grayscale': canvas.style.filter = 'grayscale(100%)'; break;
            case 'sepia': canvas.style.filter = 'sepia(80%)'; break;
            case 'vintage': canvas.style.filter = 'sepia(30%) contrast(110%) saturate(80%)'; break;
            case 'warm': canvas.style.filter = 'sepia(20%) saturate(130%)'; break;
            case 'cool': canvas.style.filter = 'hue-rotate(20deg) saturate(110%)'; break;
            case 'dramatic': canvas.style.filter = 'contrast(140%) saturate(120%)'; break;
            case 'fade': canvas.style.filter = 'contrast(80%) brightness(110%) saturate(80%)'; break;
        }
    }

    // ---- Adjustment Sliders ----
    document.querySelectorAll('.adj-range').forEach(slider => {
        slider.addEventListener('input', () => {
            // Build combined filter string from all adjustments
            const adjustments = {};
            document.querySelectorAll('.adj-range').forEach(s => {
                adjustments[s.dataset.adj] = parseInt(s.value);
            });

            const canvas = document.getElementById('editorCanvas');
            if (!canvas) return;

            let filterStr = '';
            if (adjustments.brightness) filterStr += `brightness(${100 + adjustments.brightness}%) `;
            if (adjustments.contrast) filterStr += `contrast(${100 + adjustments.contrast}%) `;
            if (adjustments.saturation) filterStr += `saturate(${100 + adjustments.saturation}%) `;
            if (adjustments.blur) filterStr += `blur(${adjustments.blur}px) `;

            canvas.style.filter = filterStr.trim() || '';
        });
    });

    // ---- Grid Toggle ----
    function toggleGrid() {
        const grid = document.querySelector('.canvas-grid');
        if (grid) {
            grid.style.display = grid.style.display === 'none' ? 'block' : 'none';
        }
    }

    // ---- Save Project ----
    const saveBtn = document.getElementById('editorSave');
    if (saveBtn) {
        saveBtn.addEventListener('click', saveProject);
    }

    function saveProject() {
        // Get project ID from URL
        const params = new URLSearchParams(window.location.search);
        const projectId = params.get('project');

        const data = {
            project_id: projectId,
            name: document.querySelector('.editor-project-name')?.textContent || 'Untitled',
            editor_type: document.body.classList.contains('editor-e') ? 'e' : 'x',
        };

        fetch('/api/save-project/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        })
        .then(r => r.json())
        .then(result => {
            if (result.status === 'ok') {
                // Show brief saved indicator
                saveBtn.textContent = 'Saved!';
                saveBtn.style.background = '#10b981';
                setTimeout(() => {
                    saveBtn.textContent = 'Save';
                    saveBtn.style.background = '';
                }, 2000);
            }
        })
        .catch(() => {
            alert('Save failed. Please log in first.');
        });
    }

    // ---- Export Button ----
    const exportBtn = document.getElementById('editorExport');
    if (exportBtn) {
        exportBtn.addEventListener('click', () => {
            alert('Export functionality simulated.\nIn production, this would download the image as PNG/JPG.');
        });
    }

    // ---- Canvas Open Button ----
    const canvasOpenBtn = document.getElementById('canvasOpenBtn');
    if (canvasOpenBtn) {
        canvasOpenBtn.addEventListener('click', () => {
            // Simulate opening an image
            const canvas = document.getElementById('editorCanvas');
            const centerText = canvas.querySelector('.canvas-center-text');
            if (centerText) {
                centerText.style.display = 'none';
            }
            // Add a gradient background to simulate an opened image
            canvas.style.background = 'linear-gradient(135deg, #1a1a2e 0%, #6366f1 50%, #ec4899 100%)';
            addHistory('Open Image');
        });
    }

    // ---- Canvas Drag-and-Drop ----
    const canvasArea = document.querySelector('.editor-canvas-area');
    if (canvasArea) {
        canvasArea.addEventListener('dragover', (e) => e.preventDefault());
        canvasArea.addEventListener('drop', (e) => {
            e.preventDefault();
            const canvas = document.getElementById('editorCanvas');
            const centerText = canvas.querySelector('.canvas-center-text');
            if (centerText) centerText.style.display = 'none';
            canvas.style.background = 'linear-gradient(135deg, #1a1a2e, #3b82f6, #10b981)';
            addHistory('Open Image (drop)');
        });
    }

    // ---- Keyboard Shortcuts ----
    document.addEventListener('keydown', (e) => {
        if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;

        // Tool shortcuts
        const toolKeys = {
            'v': 'move', 's': 'select', 'c': 'crop', 'b': 'brush',
            'e': 'eraser', 'g': 'fill', 'i': 'eyedropper', 't': 'text',
            'u': 'shape', 'm': 'marquee', 'l': 'lasso', 'w': 'magic-wand',
            'n': 'pencil', 'p': 'pen', 'o': 'dodge', 'h': 'hand', 'z': 'zoom-tool'
        };

        if (!e.ctrlKey && !e.metaKey && toolKeys[e.key]) {
            const toolBtn = document.querySelector(`[data-tool="${toolKeys[e.key]}"]`);
            if (toolBtn) {
                toolBtn.click();
                e.preventDefault();
            }
        }

        // Ctrl/Cmd shortcuts
        if (e.ctrlKey || e.metaKey) {
            switch (e.key) {
                case 'z':
                    e.preventDefault();
                    if (e.shiftKey) redo(); else undo();
                    break;
                case 'y':
                    e.preventDefault();
                    redo();
                    break;
                case '=':
                case '+':
                    e.preventDefault();
                    zoomIn();
                    break;
                case '-':
                    e.preventDefault();
                    zoomOut();
                    break;
                case '0':
                    e.preventDefault();
                    zoomFit();
                    break;
                case '1':
                    e.preventDefault();
                    setZoom(100);
                    break;
            }
        }
    });

    // ---- Initialize ----
    updateHistoryUI();
});
