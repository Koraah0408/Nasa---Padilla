// Configuración del Canvas para estrellas animadas
const canvas = document.getElementById('space-bg');
const ctx = canvas.getContext('2d');

let width, height;
let stars = [];
const numStars = 400;

// Inicializa el tamaño para que cubra toda la ventana
function resize() {
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = width;
    canvas.height = height;
}

// Clase Estrella
class Star {
    constructor() {
        this.reset();
        // Inicializamos profundidad aleatoria para que empiecen distribuidas
        this.z = Math.random() * width;
    }

    reset() {
        this.x = (Math.random() - 0.5) * width * 2;
        this.y = (Math.random() - 0.5) * height * 2;
        this.z = width;
        this.pz = this.z;
    }

    update(speed) {
        this.z -= speed;
        if (this.z < 1) {
            this.reset();
        }
    }

    draw() {
        // Proyección tridimensional simple a 2D
        let sx = (this.x / this.z) * (width / 2) + (width / 2);
        let sy = (this.y / this.z) * (height / 2) + (height / 2);

        let r = (width / this.z) * 1.5; // El radio aumenta al acercarse

        // Efecto rastro (motion blur conectando con pos anterior)
        let px = (this.x / this.pz) * (width / 2) + (width / 2);
        let py = (this.y / this.pz) * (height / 2) + (height / 2);
        this.pz = this.z;

        ctx.beginPath();
        // ctx.arc(sx, sy, r, 0, Math.PI * 2);
        ctx.moveTo(px, py);
        ctx.lineTo(sx, sy);

        // Difumina la estrella entre mas lejos este
        let alpha = 1 - (this.z / width);
        // Color ligeramente azulado/blanco para más realismo
        ctx.strokeStyle = `rgba(180, 220, 255, ${alpha})`;
        ctx.lineWidth = r;
        ctx.stroke();
    }
}

// Inicializar estrellas
function initStars() {
    for (let i = 0; i < numStars; i++) {
        stars.push(new Star());
    }
}

// Loop de animacion
function animate() {
    // Rastrero negro ligeramente transparente para no borrar del todo y generar un difuminado estelar extra (opcional)
    ctx.fillStyle = 'rgba(5, 5, 16, 1)';
    ctx.fillRect(0, 0, width, height);

    // Velocidad de movimiento estelar
    let speed = 2.0;

    stars.forEach(star => {
        star.update(speed);
        star.draw();
    });

    requestAnimationFrame(animate);
}

// Event Listeners
window.addEventListener('resize', resize);

// Arrancar
resize();
initStars();
animate();

// Utilidad extra para Smooth Scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});
