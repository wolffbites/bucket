let currentPage = 1;
let isLoading = false;
let hasMore = true;
let allData = [];
let scrollData = []; // Nur scrollbare Daten (ohne gepinnte)
let entityType = (window.APP_CONFIG && window.APP_CONFIG.entityType) || "connectors";
let searchTerm = (window.APP_CONFIG && window.APP_CONFIG.searchTerm) || "";
let pageSize = (window.APP_CONFIG && window.APP_CONFIG.pageSize) || 50;

const PIN_STORAGE_KEY_PREFIX = "metadata_pins_";

function getPinnedData(type) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_data";
    const raw = localStorage.getItem(key);
    if (!raw) return [];
    try {
        const parsed = JSON.parse(raw);
        return Array.isArray(parsed) ? parsed : [];
    } catch {
        return [];
    }
}

function getPinnedIds(type) {
    const key = PIN_STORAGE_KEY_PREFIX + type + "_ids";
    const raw = localStorage.getItem(key);
    if (!raw) return [];
    try {
        const parsed = JSON.parse(raw);
        return Array.isArray(parsed) ? parsed.filter(id => typeof id === "string") : [];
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
    const keyData = PIN_STORAGE_KEY_PREFIX + type + "_data";
    const keyIds = PIN_STORAGE_KEY_PREFIX + type + "_ids";
    localStorage.removeItem(keyData);
    localStorage.removeItem(keyIds);
}

function togglePin(id) {
    let pinnedData = getPinnedData(entityType);
    let pinnedIds = getPinnedIds(entityType);
    const existingIndex = pinnedIds.indexOf(id);
    const existingDataIndex = pinnedData.findIndex(row => row.id === id);

    if (existingIndex >= 0) {
        // Entfernen
        pinnedIds.splice(existingIndex, 1);
        if (existingDataIndex >= 0) {
            pinnedData.splice(existingDataIndex, 1);
        }
    } else {
        // Hinzufügen - suche in scrollData oder allData
        const dataRow = scrollData.find(row => row.id === id) || 
                       allData.find(row => row.id === id);
        if (dataRow) {
            pinnedData.unshift(dataRow); // An oberste Position
            pinnedIds.unshift(id);
        }
    }

    setPinnedData(entityType, pinnedData);
    setPinnedIds(entityType, pinnedIds);
    renderTable();
}

function loadPinnedData() {
    return getPinnedData(entityType);
}

async function loadData(page = 1, append = false) {
    if (isLoading) return;
    isLoading = true;
    const loadingEl = document.getElementById('table-loading');
    if (loadingEl) loadingEl.style.display = 'block';

    const url = `/api/data/${entityType}?page=${page}&size=${pageSize}&search=${encodeURIComponent(searchTerm)}`;

    try {
        const response = await fetch(url);
        if (!response.ok) {
            console.error("API Error:", response.status, await response.text());
            return;
        }
        const result = await response.json();

        const newData = (result.data || []).filter(row => {
            const pinnedIds = getPinnedIds(entityType);
            return !pinnedIds.includes(row.id);
        });

        if (append) {
            scrollData = scrollData.concat(newData);
        } else {
            scrollData = newData;
            currentPage = 1;
        }

        allData = scrollData.concat(loadPinnedData());
        hasMore = !!result.has_more;
        if (!append) {
            currentPage = 2;
        } else {
            currentPage++;
        }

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

    const pinnedData = loadPinnedData();
    const pinnedIds = getPinnedIds(entityType);

    // Header mit festen Breiten
    if (entityType === 'connectors') {
        thead.innerHTML = '<tr><th style="width: 50px;">Pin</th><th style="width: 100px;">ID</th><th style="width: 20%;">Name</th><th style="width: 20%;">Adapter</th><th style="width: 120px;">Status</th><th style="width: 100px;">Poll</th><th style="width: 120px;">Aktion</th></tr>';
    } else {
        thead.innerHTML = '<tr><th style="width: 50px;">Pin</th><th style="width: 100px;">ID</th><th style="width: 100px;">Conn.ID</th><th style="width: 35%;">Full Name</th><th style="width: 15%;">Type</th><th style="width: 120px;">Aktion</th></tr>';
    }

    const pinnedRows = [];
    const scrollRows = [];

    // Pinned Rows zuerst (in der Reihenfolge wie gespeichert)
    pinnedData.forEach(row => {
        if (!row || !row.id) return;
        const encodedFull = encodeURIComponent(JSON.stringify(row.full || {}));
        const isPinned = pinnedIds.includes(row.id);

        let rowHtml;
        if (entityType === 'connectors') {
            rowHtml = `
                <tr data-id="${row.id}" data-full="${encodedFull}">
                    <td><button type="button" class="btn-pin${isPinned ? ' pinned' : ''}" title="Entfernen">📌</button></td>
                    <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                    <td title="${row.name || ''}">${row.name || ''}</td>
                    <td title="${row.adapter || ''}">${row.adapter || ''}</td>
                    <td><span class="${row.enabled ? 'status-on' : 'status-off'}">${row.enabled ? '✅' : '❌'}</span>${row.readonly ? ' 🔒' : ''}</td>
                    <td>${row.poll || 0}</td>
                    <td>
                        <a href="/edit/connector/${row.id}" class="btn-edit">✏️</a>
                        <button type="button" class="btn-info">ℹ️</button>
                    </td>
                </tr>`;
        } else {
            rowHtml = `
                <tr data-id="${row.id}" data-full="${encodedFull}">
                    <td><button type="button" class="btn-pin${isPinned ? ' pinned' : ''}" title="Entfernen">📌</button></td>
                    <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                    <td title="${row.connector_id || ''}">${(row.connector_id || '').slice(0,8)}...</td>
                    <td title="${row.full_name || ''}">${(row.full_name || '').slice(0,60)}...</td>
                    <td>${row.data_type || ''}</td>
                    <td>
                        <a href="/edit/item/${row.id}" class="btn-edit">✏️</a>
                        <button type="button" class="btn-info">ℹ️</button>
                    </td>
                </tr>`;
        }
        pinnedRows.push(rowHtml);
    });

    // Scroll Rows
    scrollData.forEach(row => {
        if (!row || !row.id) return;
        const encodedFull = encodeURIComponent(JSON.stringify(row.full || {}));
        const isPinned = pinnedIds.includes(row.id);

        let rowHtml;
        if (entityType === 'connectors') {
            rowHtml = `
                <tr data-id="${row.id}" data-full="${encodedFull}">
                    <td><button type="button" class="btn-pin${isPinned ? ' pinned' : ''}" title="${isPinned ? 'Entfernen' : 'Fixieren'}">📌</button></td>
                    <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                    <td title="${row.name || ''}">${row.name || ''}</td>
                    <td title="${row.adapter || ''}">${row.adapter || ''}</td>
                    <td><span class="${row.enabled ? 'status-on' : 'status-off'}">${row.enabled ? '✅' : '❌'}</span>${row.readonly ? ' 🔒' : ''}</td>
                    <td>${row.poll || 0}</td>
                    <td>
                        <a href="/edit/connector/${row.id}" class="btn-edit">✏️</a>
                        <button type="button" class="btn-info">ℹ️</button>
                    </td>
                </tr>`;
        } else {
            rowHtml = `
                <tr data-id="${row.id}" data-full="${encodedFull}">
                    <td><button type="button" class="btn-pin${isPinned ? ' pinned' : ''}" title="${isPinned ? 'Entfernen' : 'Fixieren'}">📌</button></td>
                    <td title="${row.id || ''}">${(row.id || '').slice(0,8)}...</td>
                    <td title="${row.connector_id || ''}">${(row.connector_id || '').slice(0,8)}...</td>
                    <td title="${row.full_name || ''}">${(row.full_name || '').slice(0,60)}...</td>
                    <td>${row.data_type || ''}</td>
                    <td>
                        <a href="/edit/item/${row.id}" class="btn-edit">✏️</a>
                        <button type="button" class="btn-info">ℹ️</button>
                    </td>
                </tr>`;
        }

        if (!pinnedIds.includes(row.id)) {
            scrollRows.push(rowHtml);
        }
    });

    pinnedTbody.innerHTML = pinnedRows.join('');
    scrollTbody.innerHTML = scrollRows.join('');
}

let scrollTimeout;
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

document.addEventListener('DOMContentLoaded', () => {
    // Bei Tab-Wechsel: Alte Pins löschen
    const urlParams = new URLSearchParams(window.location.search);
    const currentType = urlParams.get('type') || entityType;
    
    if (currentType !== entityType) {
        clearPinnedData(entityType);
    }
    
    entityType = currentType;
    
    loadData(1, false);

    const form = document.getElementById('search-form');
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);

            const newSearch = formData.get('search') || '';
            const newPageSize = parseInt(formData.get('page_size') || 50, 10);
            const newType = formData.get('type') || entityType;

            // Bei Tabwechsel: Pins löschen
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
            if (!tr) return;
            const id = tr.getAttribute('data-id');
            if (!id) return;
            togglePin(id);
        } else if (e.target.classList.contains('btn-info')) {
            const tr = e.target.closest('tr');
            if (!tr) return;
            const encoded = tr.getAttribute('data-full');
            if (!encoded) return;
            const fullObj = JSON.parse(decodeURIComponent(encoded));
            openInfoModal(fullObj);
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
