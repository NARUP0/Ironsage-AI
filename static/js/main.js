document.addEventListener('DOMContentLoaded', () => {
    // 1. Navbar Scroll Effect
    const navbar = document.querySelector('.navbar-custom');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
    }

    // 2. Smooth Scrolling for Internal Links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // 3. AI Chat AJAX Integration
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatWindow = document.getElementById('chat-window');
    const activeSessionId = document.getElementById('active-session-id');

    if (chatForm && chatInput && chatWindow && activeSessionId) {
        // Scroll to the bottom of the chat window initially
        chatWindow.scrollTop = chatWindow.scrollHeight;

        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const messageText = chatInput.value.trim();
            if (!messageText) return;

            // Clear input and append user bubble immediately
            chatInput.value = '';
            appendMessage(messageText, 'user');
            chatWindow.scrollTop = chatWindow.scrollHeight;

            // Append a temporary loading bubble for the AI response
            const loadingBubbleId = appendMessage('<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Thinking...', 'ai');
            chatWindow.scrollTop = chatWindow.scrollHeight;

            try {
                const response = await fetch('/ai/send', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        message: messageText,
                        session_id: activeSessionId.value
                    })
                });

                const data = await response.json();
                
                // Remove loading bubble
                const loadingBubble = document.getElementById(loadingBubbleId);
                if (loadingBubble) {
                    loadingBubble.remove();
                }

                if (response.ok) {
                    appendMessage(data.coach_response, 'ai');
                } else {
                    appendMessage(`Error: ${data.error || 'Failed to get a response.'}`, 'ai');
                }
            } catch (err) {
                console.error(err);
                // Remove loading bubble
                const loadingBubble = document.getElementById(loadingBubbleId);
                if (loadingBubble) {
                    loadingBubble.remove();
                }
                appendMessage('Error: Failed to reach the coaching server.', 'ai');
            }

            chatWindow.scrollTop = chatWindow.scrollHeight;
        });
    }

    // ── Render existing AI messages from DB on page load ────────────────────
    // Messages are stored as raw markdown text in data-raw-markdown attributes.
    // We run them through formatMarkdown() so they display identically to
    // newly sent messages.
    document.querySelectorAll('[data-raw-markdown]').forEach(bubble => {
        const raw = bubble.getAttribute('data-raw-markdown');
        bubble.innerHTML = formatMarkdown(raw);
    });

    // Helper to append messages to UI
    function appendMessage(text, sender) {
        const bubble = document.createElement('div');
        const bubbleId = 'bubble-' + Date.now() + Math.random().toString(36).substr(2, 5);
        bubble.id = bubbleId;
        bubble.classList.add('message-bubble');
        
        if (sender === 'user') {
            bubble.classList.add('message-user');
            bubble.textContent = text;
        } else {
            bubble.classList.add('message-ai');
            // If it's a typing loader, use innerHTML directly; otherwise parse markdown
            if (text.includes('spinner-border')) {
                bubble.innerHTML = text;
            } else {
                bubble.innerHTML = formatMarkdown(text);
            }
        }
        
        chatWindow.appendChild(bubble);
        return bubbleId;
    }

    /**
     * Converts a subset of Markdown to safe HTML for AI coach responses.
     * Handles: ### headings, **bold**, *italic*, - bullet lists, 1. numbered lists, newlines.
     */
    function formatMarkdown(text) {
        let html = text;

        // 1. Escape raw HTML to prevent XSS
        html = html
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;");

        // 2. Headings (### and ##)
        html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
        html = html.replace(/^## (.*$)/gim,  '<h2>$1</h2>');
        html = html.replace(/^# (.*$)/gim,   '<h1>$1</h1>');

        // 3. Bold (**text**) — must come before italic
        html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');

        // 4. Italic (*text*) — single asterisks only
        html = html.replace(/\*(.*?)\*/g, '<em>$1</em>');

        // 5. Numbered lists (1. item  /  2. item)
        html = html.replace(/^\d+\.\s+(.*$)/gim, '<li>$1</li>');

        // 6. Bullet lists (- item)
        html = html.replace(/^[-•]\s+(.*$)/gim, '<li>$1</li>');

        // 7. Wrap consecutive <li> blocks in <ul>
        html = html.replace(/(<li>.*?<\/li>(\s*<br>)*)+/gis, match => {
            // Strip trailing <br> inside the wrapped block
            const clean = match.replace(/(<br\s*\/?>\s*)+$/gi, '');
            return '<ul>' + clean + '</ul>';
        });

        // 8. Convert remaining newlines to line breaks
        html = html.replace(/\n/g, '<br>');

        // 9. Clean up double <br> inside / around block elements
        html = html.replace(/(<\/h[123]>)<br>/gi, '$1');
        html = html.replace(/(<\/ul>)<br>/gi, '$1');

        return html;
    }
});
