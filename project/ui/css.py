
custom_css = """
/* Global Styles */
body, .gradio-container {
    background-color: #f8f9fa !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif !important;
}

/* Header */
header {
    margin-bottom: 2rem;
    text-align: center;
}

/* Document Panel (Left Side) */
.doc-panel {
    background: white;
    border-radius: 12px;
    padding: 20px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    height: 100%;
}

/* Chat Panel (Right Side) */
.chat-panel {
    background: white;
    border-radius: 12px;
    padding: 20px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    height: 100%;
}

/* Chatbot Area */
.chatbot-container {
    height: 600px !important;
    border: none !important;
    background-color: #f9fafb !important;
    border-radius: 8px;
}

/* User Message Bubble */
.user-message {
    background-color: #3b82f6 !important;
    color: white !important;
    border-radius: 12px 12px 0 12px !important;
    padding: 10px 16px !important;
}

/* Bot Message Bubble */
.bot-message {
    background-color: #f3f4f6 !important;
    color: #1f2937 !important;
    border-radius: 12px 12px 12px 0 !important;
    padding: 10px 16px !important;
    border: 1px solid #e5e7eb !important;
}

/* Buttons */
button.primary-btn {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    transition: all 0.2s !important;
}

button.primary-btn:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
}

button.secondary-btn {
    background: white !important;
    border: 1px solid #d1d5db !important;
    color: #374151 !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
}

button.secondary-btn:hover {
    background: #f9fafb !important;
    border-color: #9ca3af !important;
}

button.danger-btn {
    background: #fee2e2 !important;
    color: #ef4444 !important;
    border: 1px solid #fecaca !important;
    border-radius: 8px !important;
}

button.danger-btn:hover {
    background: #fecaca !important;
    color: #dc2626 !important;
}

/* File Upload Area */
.file-upload {
    border: 2px dashed #e5e7eb !important;
    border-radius: 8px !important;
    background: #f9fafb !important;
    transition: border-color 0.2s;
}

.file-upload:hover {
    border-color: #3b82f6 !important;
}

/* File List */
.file-list textarea {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    line-height: 1.5 !important;
    background-color: #f8fafc !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 8px !important;
}

/* Titles */
h2 {
    font-size: 1.25rem !important;
    font-weight: 600 !important;
    color: #111827 !important;
    margin-bottom: 1rem !important;
}

/* Status Info */
.status-info {
    font-size: 0.875rem !important;
    color: #6b7280 !important;
    margin-top: 0.5rem !important;
}
"""
