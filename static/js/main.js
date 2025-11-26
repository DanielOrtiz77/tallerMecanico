// Archivo JavaScript principal para el taller mecánico
// Funcionalidades completas para todos los templates

console.log('Taller Mecánico - JavaScript cargado correctamente');

// Esperar a que el DOM esté completamente cargado
document.addEventListener('DOMContentLoaded', function() {
    
    // ============================================
    // FUNCIONALIDAD PARA LOGIN Y REGISTRO
    // ============================================
    const wrapper = document.querySelector('.wrapper');
    const registerLink = document.querySelector('.register-link');
    const loginLink = document.querySelector('.login-link');
    
    if (registerLink && wrapper) {
        registerLink.addEventListener('click', function(e) {
            e.preventDefault();
            wrapper.classList.add('active');
        });
    }
    
    if (loginLink && wrapper) {
        loginLink.addEventListener('click', function(e) {
            e.preventDefault();
            wrapper.classList.remove('active');
        });
    }

    // ============================================
    // VALIDACIÓN DE FORMULARIOS
    // ============================================
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        // Excluir el formulario de repuestos de la validación genérica
        // porque tiene su propia validación específica
        if (form.id === 'repuestoForm') {
            return;
        }
        
        form.addEventListener('submit', function(e) {
            // Solo validar si el formulario tiene el método checkValidity (HTML5)
            if (form.checkValidity && !form.checkValidity()) {
                // El navegador mostrará los mensajes de validación HTML5
                e.preventDefault();
                e.stopPropagation();
                return false;
            }
            
            // Validación adicional para campos requeridos sin atributo required
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(function(field) {
                // Saltar campos de archivo en la validación manual
                if (field.type === 'file') {
                    return;
                }
                
                if (!field.value || !field.value.trim()) {
                    isValid = false;
                    field.style.borderColor = '#ff0000';
                    
                    // Remover el borde rojo después de que el usuario empiece a escribir
                    const removeRedBorder = function() {
                        this.style.borderColor = '';
                        this.removeEventListener('input', removeRedBorder);
                    };
                    field.addEventListener('input', removeRedBorder);
                } else {
                    field.style.borderColor = '';
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                e.stopPropagation();
                alert('Por favor, complete todos los campos requeridos.');
                return false;
            }
        });
    });

    // ============================================
    // MEJORAS PARA TABLAS
    // ============================================
    const tables = document.querySelectorAll('table');
    tables.forEach(function(table) {
        // Agregar efecto hover a las filas
        const rows = table.querySelectorAll('tbody tr');
        rows.forEach(function(row) {
            row.addEventListener('mouseenter', function() {
                this.style.backgroundColor = 'rgba(255, 255, 255, 0.1)';
                this.style.transition = 'background-color 0.3s ease';
            });
            row.addEventListener('mouseleave', function() {
                this.style.backgroundColor = '';
            });
        });
    });

    // ============================================
    // CONFIRMACIÓN ANTES DE ELIMINAR/ENVIAR
    // ============================================
    const deleteButtons = document.querySelectorAll('button[type="submit"], .btn-danger, a[href*="delete"]');
    deleteButtons.forEach(function(button) {
        if (button.textContent.toLowerCase().includes('eliminar') || 
            button.textContent.toLowerCase().includes('delete')) {
            button.addEventListener('click', function(e) {
                if (!confirm('¿Está seguro de que desea realizar esta acción?')) {
                    e.preventDefault();
                }
            });
        }
    });

    // ============================================
    // MEJORAS DE UX PARA INPUTS
    // ============================================
    const inputs = document.querySelectorAll('input, textarea, select');
    inputs.forEach(function(input) {
        // Efecto de focus mejorado
        input.addEventListener('focus', function() {
            this.style.outline = '2px solid #4CAF50';
            this.style.outlineOffset = '2px';
        });
        
        input.addEventListener('blur', function() {
            this.style.outline = '';
            this.style.outlineOffset = '';
        });
    });

    // ============================================
    // ANIMACIONES SUAVES PARA BOTONES
    // ============================================
    const buttons = document.querySelectorAll('button, .btn, a[class*="btn"]');
    buttons.forEach(function(button) {
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05)';
            this.style.transition = 'transform 0.2s ease';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
        
        button.addEventListener('click', function() {
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = 'scale(1)';
            }, 100);
        });
    });

    // ============================================
    // FORMATO DE MONEDA PARA INPUTS NUMÉRICOS
    // ============================================
    const priceInputs = document.querySelectorAll('input[type="number"][name*="precio"], input[type="number"][name*="price"]');
    priceInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            if (this.value) {
                const value = parseFloat(this.value);
                if (!isNaN(value)) {
                    this.value = value.toFixed(2);
                }
            }
        });
    });

    // ============================================
    // MENSAJES DE ÉXITO/ERROR DINÁMICOS
    // ============================================
    const errorMessages = document.querySelectorAll('.error, [style*="color: red"]');
    if (errorMessages.length > 0) {
        errorMessages.forEach(function(msg) {
            msg.style.padding = '10px';
            msg.style.margin = '10px 0';
            msg.style.borderRadius = '5px';
            msg.style.backgroundColor = 'rgba(255, 0, 0, 0.1)';
        });
    }

    // ============================================
    // SCROLL SUAVE PARA ENLACES ANCLA
    // ============================================
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#' && href.length > 1) {
                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });

    // ============================================
    // PREVENIR DOBLE ENVÍO DE FORMULARIOS
    // ============================================
    forms.forEach(function(form) {
        let isSubmitting = false;
        form.addEventListener('submit', function(e) {
            // Solo prevenir doble envío si el formulario es válido
            if (isSubmitting && form.checkValidity()) {
                e.preventDefault();
                return false;
            }
            
            // Validar el formulario antes de prevenir doble envío
            if (form.checkValidity()) {
                isSubmitting = true;
                
                const submitButton = form.querySelector('button[type="submit"], input[type="submit"]');
                if (submitButton) {
                    submitButton.disabled = true;
                    const originalText = submitButton.textContent || submitButton.value;
                    submitButton.textContent = 'Procesando...';
                    submitButton.value = 'Procesando...';
                    
                    // Re-habilitar después de 5 segundos por si hay un error
                    setTimeout(function() {
                        isSubmitting = false;
                        submitButton.disabled = false;
                        submitButton.textContent = originalText;
                        submitButton.value = originalText;
                    }, 5000);
                }
            }
        });
    });

    console.log('Todas las funcionalidades JavaScript han sido inicializadas correctamente.');
});

