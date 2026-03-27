function updateTime() {
    const now = new Date();
    document.getElementById('current-time').textContent = now.toLocaleTimeString() + ' | ' + now.toLocaleDateString();
}

setInterval(updateTime, 1000);
updateTime();

async function loadBriefings() {
    try {
        const response = await fetch('briefings.json');
        const briefings = await response.json();
        
        const grid = document.getElementById('briefing-grid');
        grid.innerHTML = '';

        briefings.forEach((item, index) => {
            const card = document.createElement('div');
            card.className = 'briefing-card';
            card.style.animationDelay = `${index * 0.1}s`;
            
            card.innerHTML = `
                <span class="topic-tag">[${item.topic.toUpperCase()}]</span>
                <h2>${item.title.split(':')[1] || item.title}</h2>
                <p>${item.summary}</p>
            `;
            
            grid.appendChild(card);
        });
    } catch (error) {
        console.error('Error loading briefings:', error);
        document.getElementById('briefing-grid').innerHTML = `
            <div class="error">
                FAILED TO SYNC WITH DATA STREAM. <br>
                PLEASE ENSURE 'briefings.json' EXISTS BY RUNNING 'briefing_generator.py'.
            </div>
        `;
    }
}

document.addEventListener('DOMContentLoaded', loadBriefings);
