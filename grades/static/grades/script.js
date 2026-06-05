// Load training sessions from the API
function loadSessions(category = 'All') {

    fetch('/api/sessions/')

    .then(response => response.json())

    .then(data => {

        const container =
            document.querySelector('#sessions-container');

        container.innerHTML = '';

        let sessions = data.sessions;

        // Filter by category
        if (category !== 'All') {

            sessions = sessions.filter(
                session => session.category === category
            );

        }

        sessions.forEach(session => {

            const card =
                document.createElement('div');

            card.className = 'session-card';

            card.innerHTML = `
                <h3>${session.title}</h3>

                <p>
                    Category:
                    ${session.category}
                </p>

                <p>
                    Duration:
                    ${session.duration} min
                </p>

                <p>
                    Intensity:
                    ${session.intensity}/10
                </p>

                <p>
                    ${session.notes}
                </p>
            `;

            container.append(card);

        });

    })

    .catch(error => {

        console.log(
            'Error loading sessions:',
            error
        );

    });

}


// Run after page loads
document.addEventListener('DOMContentLoaded', () => {

    loadSessions();

    // Filter buttons
    document.querySelectorAll('[data-category]')
    .forEach(button => {

        button.addEventListener('click', () => {

            const category =
                button.dataset.category;

            loadSessions(category);

        });

    });

});