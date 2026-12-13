class TableFeatures {
    constructor(tableId) {
        this.table = document.getElementById(tableId);
        this.thead = this.table.querySelector('thead');
        this.resizeHandleSize = 6;
        this.minColumnWidth = 80;
        this.columnWidths = JSON.parse(localStorage.getItem(`table_column_widths_${tableId}`) || '{}');
        this.sortColumn = null;
        this.sortDirection = 'asc';
        
        this.init();
    }

    init() {
        this.initResizableColumns();
        this.initSorting();
    }

    initResizableColumns() {
        const thElements = this.thead.querySelectorAll('th');
        
        thElements.forEach((th, index) => {
            if (index === 0 || index === thElements.length - 1) return;
            
            const existingHandle = th.querySelector('.column-resize-handle');
            if (existingHandle) existingHandle.remove();

            const resizeHandle = document.createElement('div');
            resizeHandle.className = 'column-resize-handle';
            th.appendChild(resizeHandle);

            let startX, startWidth, currentIndex = index;

            const onMouseDown = (e) => {
                e.preventDefault();
                e.stopPropagation();
                startX = e.pageX;
                startWidth = th.offsetWidth;
                document.body.classList.add('column-resizing');
                document.addEventListener('mousemove', onMouseMove);
                document.addEventListener('mouseup', onMouseUp);
            };

            const onMouseMove = (e) => {
                const newWidth = Math.max(this.minColumnWidth, startWidth + (e.pageX - startX));
                this.setColumnWidth(currentIndex, newWidth);
                
                const columnKey = `${this.table.id}_${currentIndex}`;
                this.columnWidths[columnKey] = newWidth;
                localStorage.setItem(`table_column_widths_${this.table.id}`, JSON.stringify(this.columnWidths));
            };

            const onMouseUp = () => {
                document.body.classList.remove('column-resizing');
                document.removeEventListener('mousemove', onMouseMove);
                document.removeEventListener('mouseup', onMouseUp);
            };

            resizeHandle.addEventListener('mousedown', onMouseDown);
        });

        this.applySavedWidths();
    }

    setColumnWidth(columnIndex, width) {
        const thElements = this.thead.querySelectorAll('th');
        const pinnedRows = this.table.querySelectorAll('#pinned-tbody tr');
        const scrollRows = this.table.querySelectorAll('#scroll-tbody tr');

        [thElements, ...pinnedRows, ...scrollRows].forEach(rows => {
            rows.forEach(row => {
                if (row.cells[columnIndex]) {
                    const cell = row.cells[columnIndex];
                    cell.style.width = `${width}px`;
                    cell.style.minWidth = `${width}px`;
                    cell.style.maxWidth = `${width}px`;
                }
            });
        });
    }

    applySavedWidths() {
        Object.keys(this.columnWidths).forEach(key => {
            const match = key.match(/data-table_(\d+)/);
            if (match) {
                const columnIndex = parseInt(match[1]);
                this.setColumnWidth(columnIndex, this.columnWidths[key]);
            }
        });
    }

    initSorting() {
        const thElements = this.thead.querySelectorAll('th:not(:first-child):not(:last-child)');
        
        thElements.forEach((th, globalIndex) => {
            if (globalIndex === 0 || globalIndex === thElements.length - 1) return;
            
            th.classList.add('sortable');
            th.style.cursor = 'pointer';

            let sortIcon = th.querySelector('.sort-icon');
            if (!sortIcon) {
                sortIcon = document.createElement('span');
                sortIcon.className = 'sort-icon';
                sortIcon.innerHTML = ' ↕️';
                th.appendChild(sortIcon);
            }

            th.addEventListener('click', (e) => {
                if (e.target.closest('.column-resize-handle')) return;
                const columnIndex = Array.from(th.parentNode.children).indexOf(th);
                this.sortTable(columnIndex);
            });
        });
    }

    sortTable(columnIndex) {
        const scrollTbody = this.table.querySelector('#scroll-tbody');
        const rows = Array.from(scrollTbody.rows);
        
        rows.sort((a, b) => {
            const aText = a.cells[columnIndex]?.textContent?.trim() || '';
            const bText = b.cells[columnIndex]?.textContent?.trim() || '';
            
            if (this.sortColumn === columnIndex) {
                this.sortDirection = this.sortDirection === 'asc' ? 'desc' : 'asc';
            } else {
                this.sortDirection = 'asc';
                this.sortColumn = columnIndex;
            }

            return this.sortDirection === 'asc' 
                ? aText.localeCompare(bText)
                : bText.localeCompare(aText);
        });

        rows.forEach(row => scrollTbody.appendChild(row));
        this.updateSortIcons(columnIndex);
        this.initResizableColumns();
    }

    updateSortIcons(activeColumn) {
        const thElements = this.thead.querySelectorAll('th.sortable');
        thElements.forEach((th, index) => {
            const sortIcon = th.querySelector('.sort-icon');
            if (sortIcon) {
                if (index === activeColumn) {
                    sortIcon.innerHTML = this.sortDirection === 'asc' ? ' ↑' : ' ↓';
                    sortIcon.style.opacity = '1';
                } else {
                    sortIcon.innerHTML = ' ↕️';
                    sortIcon.style.opacity = '0.4';
                }
            }
        });
    }
}

window.TableFeatures = TableFeatures;
