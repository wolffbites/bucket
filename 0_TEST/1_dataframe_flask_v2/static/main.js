let currentPage = 1;
let isLoading = false;
let hasMore = true;
let allData = [];
let scrollData = [];
let entityType = (window.APP_CONFIG && window.APP_CONFIG.entityType) || "connectors";
let searchTerm = (window.APP_CONFIG && window.APP_CONFIG.searchTerm) || "";
let pageSize = (window.APP_CONFIG && window.APP_CONFIG.pageSize) || 50;
let tableFeatures = null;

const PIN_STORAGE_KEY_PREFIX = "metadata_pins_";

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

async function loadData(page = 1, append = false) {
    if (isLoading) return;
    isLoading = true;
    const loadingEl = document.getElementById('table-loading');
    if (loadingEl) loadingEl.style.display = 'block';

    const url = `/api/data/${entityType}?page=${page}&size=${pageSize}&search=${encodeURIComponent(searchTerm)}`;

    try {
        const response = await fetch(url);
        const result = await response.json();

        const newData = (result.data || []).filter(row => 
            !getPinnedIds(entityType).includes(row.id)
        );

        if (append) {
            scrollData = scrollData.concat(newData);
        } else {
            scrollData = newData;
            currentPage = 1;
        }

        allData = scrollData.concat(getPinnedData(entityType));
        hasMore = !!result.has_more;
        if (!append) currentPage = 2;
        else currentPage++;

        renderTable();
    } catch (e) {
        console.error('Fehler:', e);
    } finally {
        isLoading = false;
        if (loadingEl) loadingEl.style.display = 'none';
        const endEl = document.getElementById('table-end');
        if (endEl) {
            endEl.style.display = hasMore ? 'none' : 'block';
            endEl.parentElement.classList.toggle('no-more', !hasMore);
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

    if (entityType === 'connectors') {
        thead.innerHTML = `
            <tr>
                <th style="width: 50px;">Pin</th>
                <th style="width: 100px;">ID</th>
                <th>Name</th>
                <th>Adapter</th>
                <th style="width: 120px;">Status</th>
                <th style="width: 100px;">Poll</th>
                <th style="width: 120px;">Aktion</th>
            </tr>`;
    } else {
        thead.innerHTML = `
            <tr>
                <th style="width: 50px;">Pin</th>
                <th style="width: 100px;">ID</th>
                <th style="width: 100px;">Conn.ID</th>
                <th>Full Name</th>
                <th>Type</th>
                <th style="width: 120px;">Aktion</th>
            </tr>`;
    }

    const pinnedRows = pinnedData.map(row => createRowHtml(row, true));
    const scrollRows = scrollData
        .filter(row => !pinnedIds.includes(row.id))
        .map(row => createRowHtml(row, false));

    pinnedTbody.innerHTML = pinnedRows.join('');
    scrollTbody.innerHTML = scrollRows.join('');

    setTimeout(() => {
        if (window.TableFeatures) {
            tableFeatures = new window.TableFeatures('data-table');
        }
    }, 50);
}

function createRowHtml(row, isPinned) {
    const encodedFull = encodeURIComponent(JSON.stringify(row.full || {}));
    const pinClass = isPinned ? ' pinned' : '';
    const pinTitle = isPinned ? 'Entfernen' : 'Fixieren';

    if (entityType === 'connectors') {
        return `
            <tr data-id="${row.id}" data-full="${encodedFull}">
                <td><button type="button" class="btn-pin${pinClass}" title="${pinTitle}">📌</button></td>
                <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                <td title="${row.name || ''}">${row.name || ''}</td>
                <td title="${row.adapter || ''}">${row.adapter || ''}</td>
                <td><span class="${row.enabled ? 'status-on' : 'status-off'}">${row.enabled ? '✅' : '❌'}</span>${row.readonly ? ' 🔒' : ''}</td>
                <td>${row.poll || 0}</td>
                <td><a href="/edit/connector/${row.id}" class="btn-edit">✏️</a><button type="button" class="btn-info">ℹ️</button></td>
            </tr>`;
    } else {
        return `
            <tr data-id="${row.id}" data-full="${encodedFull}">
                <td><button type="button" class="btn-pin${pinClass}" title="${pinTitle}">📌</button></td>
                <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                <td title="${row.connector_id || ''}">${(row.connector_id || '').slice(0,8)}...</td>
                <td title="${row.full_name || ''}">${(row.full_name || '').slice(0,60)}...</td>
                <td>${row.data_type || ''}</td>
                <td><a href="/edit/item/${row.id}" class="btn-edit">✏️</a><button type="button" class="btn-info">ℹ️</button></td>
            </tr>`;
    }
}

let scrollTimeout;
document.addEventListener('DOMContentLoaded', () => {
    const scrollContainer = document.querySelector('.table-scroll-container');
    if (scrollContainer) {
        scrollContainer.addEventListener('scroll', () => {
            clearTimeout(scrollTimeout);
            scrollTimeout = setTimeout(() => {
                const scrollTop = scrollContainer.scrollTop;
                const scrollHeight = scrollContainer.scrollHeight;
                const clientHeight = scrollContainer.clientHeight;
                if (scrollTop + clientHeight >= scrollHeight - 400 && hasMore && !isLoading) {
                    loadData(currentPage, true);
                }
            }, 100);
        }, { passive: true });
    }

    clearAllPinnedData();
    loadData(1, false);

    const form = document.getElementById('search-form');
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            const newSearch = formData.get('search') || '';
            const newPageSize = parseInt(formData.get('page_size') || 50, 10);
            const newType = formData.get('type') || entityType;

            if (newType !== entityType) {
                clearPinnedData(entityType);
                entityType = newType;
                scrollData = [];
                allData = [];
                currentPage = 1;
                hasMore = true;
            }

            searchTerm = newSearch;
            pageSize = newPageSize;
            currentPage = 1;
            scrollData = [];
            allData = [];
            loadData(1, false);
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
