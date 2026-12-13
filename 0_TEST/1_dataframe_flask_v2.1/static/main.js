let allData = [];
let scrollData = [];
let entityType = (window.APP_CONFIG && window.APP_CONFIG.entityType) || "connectors";
let searchTerm = (window.APP_CONFIG && window.APP_CONFIG.searchTerm) || "";
let tableFeatures = null;

const PIN_STORAGE_KEY_PREFIX = "metadata_pins_";

const COLUMN_CONFIG = {
    connectors: [
        { key: 'pin', label: 'Pin', fixed: true },
        { key: 'id', label: 'ID' },
        { key: 'name', label: 'Name' },
        { key: 'adapter', label: 'Adapter' },
        { key: 'status', label: 'Status' },
        { key: 'poll', label: 'Poll' },
        { key: 'action', label: 'Aktion', fixed: true }
    ],
    items: [
        { key: 'pin', label: 'Pin', fixed: true },
        { key: 'id', label: 'ID' },
        { key: 'connector_id', label: 'Conn.ID' },
        { key: 'full_name', label: 'Full Name' },
        { key: 'data_type', label: 'Type' },
        { key: 'action', label: 'Aktion', fixed: true }
    ]
};

function getPinnedData(type) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_data";
    const raw = localStorage.getItem(key);
    if (!raw) return [];
    try {
        return JSON.parse(raw);
    } catch {
        return [];
    }
}

function getPinnedIds(type) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_ids";
    const raw = localStorage.getItem(key);
    if (!raw) return [];
    try {
        return JSON.parse(raw).filter(id => typeof id === "string");
    } catch {
        return [];
    }
}

function setPinnedData(type, pinnedData) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_data";
    localStorage.setItem(key, JSON.stringify(pinnedData || []));
}

function setPinnedIds(type, ids) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_ids";
    localStorage.setItem(key, JSON.stringify(ids || []));
}

function clearPinnedData(type) {
    localStorage.removeItem(PIN_STORAGE_KEY_PREFIX + type + "_data");
    localStorage.removeItem(PIN_STORAGE_KEY_PREFIX + type + "_ids");
}

function clearAllPinnedData() {
    ['connectors', 'items'].forEach(type => clearPinnedData(type));
}

function togglePin(id) {
    let pinnedData = getPinnedData(entityType);
    let pinnedIds = getPinnedIds(entityType);
    const existingIndex = pinnedIds.indexOf(id);

    if (existingIndex >= 0) {
        pinnedIds.splice(existingIndex, 1);
        pinnedData.splice(existingIndex, 1);
    } else {
        const dataRow = scrollData.find(row => row.id === id);
        if (dataRow) {
            pinnedData.unshift(dataRow);
            pinnedIds.unshift(id);
        }
    }

    setPinnedData(entityType, pinnedData);
    setPinnedIds(entityType, pinnedIds);
    renderTable();
}

async function loadData() {
    const loadingEl = document.getElementById('table-loading');
    if (loadingEl) loadingEl.style.display = 'block';

    const url = `/api/data/${entityType}?search=${encodeURIComponent(searchTerm)}`;

    try {
        const response = await fetch(url);
        const result = await response.json();

        const pinnedIds = getPinnedIds(entityType);
        scrollData = (result.data || []).filter(row => !pinnedIds.includes(row.id));
        allData = scrollData.concat(getPinnedData(entityType));

        renderTable();
    } catch (e) {
        console.error('Fehler:', e);
    } finally {
        if (loadingEl) loadingEl.style.display = 'none';
        const endEl = document.getElementById('table-end');
        if (endEl) {
            endEl.style.display = 'block';
        }
    }
}

function renderTable() {
    const thead = document.getElementById('table-head');
    const pinnedTbody = document.getElementById('pinned-tbody');
    const scrollTbody = document.getElementById('scroll-tbody');

    if (!thead || !pinnedTbody || !scrollTbody) return;

    const pinnedData = getPinnedData(entityType);
    const pinnedIds = getPinnedIds(entityType);
    const columns = COLUMN_CONFIG[entityType];

    const headerHtml = `
        <tr>
            ${columns.map((col, index) => `
                <th 
                    data-col-key="${col.key}"
                    ${col.fixed ? 'data-fixed="1"' : ''}
                    draggable="${col.fixed ? 'false' : 'true'}"
                >
                    <span class="th-label">${col.label}</span>
                    ${(!col.fixed && col.key !== 'pin' && col.key !== 'action') ? `
                        <button type="button" class="sort-dropdown-toggle">▾</button>
                        <div class="sort-dropdown-menu" data-col-index="${index}">
                            <button data-sort="asc">Aufsteigend</button>
                            <button data-sort="desc">Absteigend</button>
                        </div>
                    ` : ''}
                </th>
            `).join('')}
        </tr>`;
    thead.innerHTML = headerHtml;

    const pinnedRows = pinnedData.map(row => createRowHtml(row, true, columns));
    const scrollRows = scrollData
        .filter(row => !pinnedIds.includes(row.id))
        .map(row => createRowHtml(row, false, columns));

    pinnedTbody.innerHTML = pinnedRows.join('');
    scrollTbody.innerHTML = scrollRows.join('');

    setTimeout(() => {
        initColumnDragAndDrop('data-table');
        if (window.TableFeatures) {
            tableFeatures = new window.TableFeatures('data-table');
        }
    }, 50);
}

function createRowHtml(row, isPinned, columns) {
    const encodedFull = encodeURIComponent(JSON.stringify(row.full || {}));
    const pinClass = isPinned ? ' pinned' : '';
    const pinTitle = isPinned ? 'Entfernen' : 'Fixieren';

    const cellsHtml = columns.map(col => {
        switch (col.key) {
            case 'pin':
                return `<td><button type="button" class="btn-pin${pinClass}" title="${pinTitle}">📌</button></td>`;
            case 'id':
                return `<td title="${row.id || ''}">${row.id || ''}</td>`;
            case 'connector_id':
                return `<td title="${row.connector_id || ''}">${row.connector_id || ''}</td>`;
            case 'name':
                return `<td class="cell-multiline" title="${row.name || ''}">${row.name || ''}</td>`;
            case 'adapter':
                return `<td class="cell-multiline" title="${row.adapter || ''}">${row.adapter || ''}</td>`;
            case 'status':
                return `<td><span class="${row.enabled ? 'status-on' : 'status-off'}">${row.enabled ? '✅' : '❌'}</span>${row.readonly ? ' 🔒' : ''}</td>`;
            case 'poll':
                return `<td>${row.poll || 0}</td>`;
            case 'full_name':
                return `<td class="cell-multiline" title="${row.full_name || ''}">${row.full_name || ''}</td>`;
            case 'data_type':
                return `<td>${row.data_type || ''}</td>`;
            case 'action':
                if (entityType === 'connectors') {
                    return `<td><a href="/edit/connector/${row.id}" class="btn-edit">✏️</a><button type="button" class="btn-info">ℹ️</button></td>`;
                } else {
                    return `<td><a href="/edit/item/${row.id}" class="btn-edit">✏️</a><button type="button" class="btn-info">ℹ️</button></td>`;
                }
            default:
                return '<td></td>';
        }
    }).join('');

    return `<tr data-id="${row.id}" data-full="${encodedFull}">${cellsHtml}</tr>`;
}

function initColumnDragAndDrop(tableId) {
    const table = document.getElementById(tableId);
    if (!table) return;

    const thead = table.querySelector('thead');
    const ths = Array.from(thead.querySelectorAll('th'));

    let dragIndex = null;

    ths.forEach((th, index) => {
        if (th.dataset.fixed === '1') return;

        th.addEventListener('dragstart', (e) => {
            dragIndex = index;
            e.dataTransfer.effectAllowed = 'move';
            th.classList.add('dragging-col');
        });

        th.addEventListener('dragend', () => {
            th.classList.remove('dragging-col');
            dragIndex = null;
        });

        th.addEventListener('dragover', (e) => {
            e.preventDefault();
            e.dataTransfer.dropEffect = 'move';
        });

        th.addEventListener('drop', (e) => {
            e.preventDefault();
            const currentThs = Array.from(thead.querySelectorAll('th'));
            const targetIndex = currentThs.indexOf(th);

            if (dragIndex === null || dragIndex === targetIndex) return;

            const fromTh = currentThs[dragIndex];
            const toTh = currentThs[targetIndex];
            if (toTh.dataset.fixed === '1') return;

            moveColumn(table, dragIndex, targetIndex);
            updateColumnConfigOrder();
        });
    });
}

function moveColumn(table, fromIndex, toIndex) {
    const rows = table.querySelectorAll('tr');
    rows.forEach(row => {
        const cells = row.children;
        if (!cells[fromIndex] || !cells[toIndex]) return;
        const fromCell = cells[fromIndex];
        if (fromIndex < toIndex) {
            row.insertBefore(fromCell, cells[toIndex].nextSibling);
        } else {
            row.insertBefore(fromCell, cells[toIndex]);
        }
    });
}

function updateColumnConfigOrder() {
    const cols = COLUMN_CONFIG[entityType];
    const ths = Array.from(document.querySelector('#table-head tr').children);
    const orderedKeys = ths.map(th => th.getAttribute('data-col-key'));

    COLUMN_CONFIG[entityType] = orderedKeys.map(key => cols.find(c => c.key === key));
}

function sortByColumnIndex(columnIndex, direction) {
    const table = document.getElementById('data-table');
    const scrollTbody = table.querySelector('#scroll-tbody');
    const rows = Array.from(scrollTbody.rows);

    rows.sort((a, b) => {
        const aText = (a.cells[columnIndex]?.textContent || '').trim();
        const bText = (b.cells[columnIndex]?.textContent || '').trim();

        if (direction === 'asc') {
            return aText.localeCompare(bText, undefined, { numeric: true });
        } else {
            return bText.localeCompare(aText, undefined, { numeric: true });
        }
    });

    rows.forEach(r => scrollTbody.appendChild(r));
}

document.addEventListener('DOMContentLoaded', () => {
    clearAllPinnedData();
    loadData();

    const form = document.getElementById('search-form');
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            const newSearch = formData.get('search') || '';
            const newType = formData.get('type') || entityType;

            if (newType !== entityType) {
                clearPinnedData(entityType);
                entityType = newType;
                scrollData = [];
                allData = [];
            }

            searchTerm = newSearch;
            scrollData = [];
            allData = [];
            loadData();
        });
    }

    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('btn-pin')) {
            const tr = e.target.closest('tr');
            const id = tr?.getAttribute('data-id');
            if (id) togglePin(id);
        } else if (e.target.classList.contains('btn-info')) {
            const tr = e.target.closest('tr');
            const encoded = tr?.getAttribute('data-full');
            if (encoded) {
                const fullObj = JSON.parse(decodeURIComponent(encoded));
                openInfoModal(fullObj);
            }
        } else if (e.target.id === 'modal-close' || e.target === document.getElementById('info-modal')) {
            const modal = document.getElementById('info-modal');
            if (modal) modal.style.display = 'none';
        } else if (e.target.classList.contains('sort-dropdown-toggle')) {
            e.stopPropagation();
            const menu = e.target.parentElement.querySelector('.sort-dropdown-menu');
            document.querySelectorAll('.sort-dropdown-menu').forEach(m => {
                if (m !== menu) m.classList.remove('open');
            });
            if (menu) menu.classList.toggle('open');
        } else if (e.target.closest('.sort-dropdown-menu')) {
            const btn = e.target;
            const menu = btn.closest('.sort-dropdown-menu');
            const sortDir = btn.getAttribute('data-sort');
            const colIndex = parseInt(menu.getAttribute('data-col-index'), 10);
            sortByColumnIndex(colIndex, sortDir);
            menu.classList.remove('open');
        } else {
            document.querySelectorAll('.sort-dropdown-menu').forEach(m => m.classList.remove('open'));
        }
    });
});

function openInfoModal(fullObj) {
    const modal = document.getElementById('info-modal');
    const body = document.getElementById('modal-body');
    const title = document.getElementById('modal-title');
    if (!modal || !body || !title) return;

    title.textContent = fullObj.Name || fullObj.FullName || fullObj.Id || "Details";
    body.textContent = JSON.stringify(fullObj, null, 2);
    modal.style.display = 'flex';
}
