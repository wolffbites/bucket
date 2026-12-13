class TableFeatures {
    constructor(tableId) {
        this.table = document.getElementById(tableId);
        this.thead = this.table.querySelector('thead');
        this.resizeHandleSize = 6;
        this.minColumnWidth = 80;
        this.columnWidths = JSON.parse(localStorage.getItem(`table_column_widths_${tableId}`) || '{}');
        
        this.init();
    }

    init() {
        this.initResizableColumns();
    }

    initResizableColumns() {
        const thElements = this.thead.querySelectorAll('th');
        
        thElements.forEach((th, index) => {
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

        thElements.forEach(th => {
            if (th.cellIndex === columnIndex) {
                th.style.width = `${width}px`;
                th.style.minWidth = `${width}px`;
                th.style.maxWidth = `${width}px`;
            }
        });

        pinnedRows.forEach(row => {
            if (row.cells[columnIndex]) {
                const cell = row.cells[columnIndex];
                cell.style.width = `${width}px`;
                cell.style.minWidth = `${width}px`;
                cell.style.maxWidth = `${width}px`;
            }
        });

        scrollRows.forEach(row => {
            if (row.cells[columnIndex]) {
                const cell = row.cells[columnIndex];
                cell.style.width = `${width}px`;
                cell.style.minWidth = `${width}px`;
                cell.style.maxWidth = `${width}px`;
            }
        });
    }

    applySavedWidths() {
        Object.keys(this.columnWidths).forEach(key => {
            const parts = key.split('_');
            const columnIndex = parseInt(parts[parts.length - 1], 10);
            this.setColumnWidth(columnIndex, this.columnWidths[key]);
        });
    }
}

window.TableFeatures = TableFeatures;
