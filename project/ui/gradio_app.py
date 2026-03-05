import gradio as gr
from core.chat_interface import ChatInterface
from core.document_manager import DocumentManager
from core.rag_system import RAGSystem
from .css import custom_css

def create_gradio_ui():
    rag_system = RAGSystem()
    rag_system.initialize()
    
    doc_manager = DocumentManager(rag_system)
    chat_interface = ChatInterface(rag_system)
    
    def format_file_list():
        files = doc_manager.get_markdown_files()
        if not files:
            return "📭 No documents available in the knowledge base"
        return "\n".join([f"{f}" for f in files])
    
    def upload_handler(files, progress=gr.Progress()):
        if not files:
            return None, format_file_list()
            
        added, skipped = doc_manager.add_documents(
            files, 
            progress_callback=lambda p, desc: progress(p, desc=desc)
        )
        
        gr.Info(f"✅ Added: {added} | Skipped: {skipped}")
        return None, format_file_list()
    
    def clear_handler():
        doc_manager.clear_all()
        gr.Info(f"🗑️ Removed all documents")
        return format_file_list()
    
    def chat_handler(msg, hist):
        return chat_interface.chat(msg, hist)
    
    def clear_chat_handler():
        chat_interface.clear_session()
    
    with gr.Blocks(title="Agentic RAG Assistant") as demo:
        with gr.Row(elem_id="header"):
            gr.Markdown("# 🤖 Agentic RAG Assistant")
            gr.Markdown("Your intelligent document researcher and chat assistant.")

        with gr.Row():
            # Left Column: Document Management
            with gr.Column(scale=1, elem_classes="doc-panel"):
                gr.Markdown("## 📁 Document Management")
                
                files_input = gr.File(
                    label="Upload PDF or Markdown",
                    file_count="multiple",
                    type="filepath",
                    height=150,
                    elem_classes="file-upload"
                )
                
                add_btn = gr.Button("🚀 Add Documents", variant="primary", elem_classes="primary-btn")
                
                gr.Markdown("### 📄 Knowledge Base")
                file_list = gr.Textbox(
                    value=format_file_list(),
                    interactive=False,
                    lines=10,
                    elem_classes="file-list",
                    show_label=False
                )
                
                with gr.Row():
                    refresh_btn = gr.Button("🔄 Refresh", elem_classes="secondary-btn")
                    clear_btn = gr.Button("🗑️ Clear All", elem_classes="danger-btn")

            # Right Column: Chat Interface
            with gr.Column(scale=2, elem_classes="chat-panel"):
                gr.Markdown("## 💬 Chat with your Docs")
                
                chatbot = gr.Chatbot(
                    height=650, 
                    placeholder="Ask me anything about your documents!",
                    show_label=False,
                    elem_classes="chatbot-container"
                )
                
                with gr.Row():
                    msg_input = gr.Textbox(
                        placeholder="Type your question here...",
                        show_label=False,
                        scale=9
                    )
                    submit_btn = gr.Button("Send", variant="primary", scale=1, elem_classes="primary-btn")

                def user_msg(user_message, history):
                    # history is a list of dicts: [{"role": "user", "content": "..."}]
                    return "", history + [{"role": "user", "content": user_message}]

                def bot_msg(history):
                    # Extract last user message
                    last_msg = history[-1]["content"]
                    
                    # Ensure it's a string, just in case Gradio passes something else
                    if isinstance(last_msg, list):
                        # Handle case where Gradio might pass file messages as list
                        # For text-only chat, we assume the first element or join them
                        user_message = " ".join([str(x) for x in last_msg])
                    else:
                        user_message = str(last_msg)
                    
                    # Pass empty history for RAG context (managed by thread_id)
                    bot_response = chat_handler(user_message, []) 
                    
                    history.append({"role": "assistant", "content": bot_response})
                    return history

                msg_input.submit(user_msg, [msg_input, chatbot], [msg_input, chatbot], queue=False).then(
                    bot_msg, chatbot, chatbot
                )
                submit_btn.click(user_msg, [msg_input, chatbot], [msg_input, chatbot], queue=False).then(
                    bot_msg, chatbot, chatbot
                )
                
                clear_chat_btn = gr.Button("🧹 Clear Chat History", elem_classes="secondary-btn")
                clear_chat_btn.click(lambda: None, None, chatbot, queue=False).then(clear_chat_handler)

        # Event handlers for Doc Management
        add_btn.click(
            upload_handler, 
            [files_input], 
            [files_input, file_list], 
            show_progress="full"
        )
        refresh_btn.click(format_file_list, None, file_list)
        clear_btn.click(clear_handler, None, file_list)
    
    return demo