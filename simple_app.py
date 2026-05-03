import streamlit as st
import os
from simple_chatbot import SimpleNoveChatbot

st.set_page_config(
    page_title="Nove - Nova's Enhanced Virtual Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS for corporate dashboard
st.markdown("""
<style>
    /* Professional color variables */
    :root {
        --primary-color: #1e3a8a;
        --secondary-color: #3b82f6;
        --accent-color: #60a5fa;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --dark-bg: #111827;
        --light-bg: #f9fafb;
        --card-bg: #ffffff;
        --text-primary: #111827;
        --text-secondary: #6b7280;
        --border-color: #e5e7eb;
        --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    /* Professional header styling */
    .main-header {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        padding: 3rem 2rem;
        border-radius: 1rem;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
        box-shadow: var(--shadow-lg);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M 10 0 L 0 0 0 10" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="0.5"/></pattern></defs><rect width="100" height="100" fill="url(%23grid)"/></svg>');
        opacity: 0.3;
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
        position: relative;
        z-index: 1;
    }
    
    /* Professional chat message styling */
    .chat-message {
        padding: 1.5rem;
        border-radius: 1rem;
        margin-bottom: 1.5rem;
        display: flex;
        flex-direction: column;
        box-shadow: var(--shadow-md);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid var(--border-color);
        position: relative;
    }
    
    .chat-message:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-lg);
        border-color: var(--accent-color);
    }
    
    .user-message {
        background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
        border-left: 4px solid var(--secondary-color);
        color: var(--text-primary);
    }
    
    .bot-message {
        background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
        border-left: 4px solid var(--success-color);
        color: var(--text-primary);
    }
    
    .chat-message strong {
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
        display: block;
    }
    
    /* Professional source info styling */
    .source-info {
        font-size: 0.85rem;
        color: var(--text-secondary);
        margin-top: 1rem;
        padding: 1rem;
        background: var(--light-bg);
        border: 1px solid var(--border-color);
        border-radius: 0.75rem;
        font-weight: 500;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .source-info::before {
        content: '📚';
        font-size: 1rem;
    }
    
    /* Professional stats cards */
    .stats-card {
        background: var(--card-bg);
        padding: 1.25rem;
        border-radius: 0.75rem;
        border-left: 4px solid var(--secondary-color);
        box-shadow: var(--shadow-sm);
        margin-bottom: 0.75rem;
        transition: all 0.3s ease;
        border: 1px solid var(--border-color);
    }
    
    .stats-card:hover {
        box-shadow: var(--shadow-md);
        transform: translateY(-1px);
        border-color: var(--accent-color);
    }
    
    .stats-card strong {
        color: var(--primary-color);
        font-weight: 600;
    }
    
    /* Professional category pills */
    .category-pill {
        display: inline-block;
        padding: 0.5rem 1rem;
        background: linear-gradient(135deg, var(--secondary-color) 0%, var(--accent-color) 100%);
        color: white;
        border-radius: 2rem;
        font-size: 0.85rem;
        font-weight: 500;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
        box-shadow: var(--shadow-sm);
        transition: all 0.3s ease;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .category-pill:hover {
        transform: translateY(-1px);
        box-shadow: var(--shadow-md);
    }
    
    /* Professional welcome message */
    .welcome-message {
        text-align: center;
        padding: 3rem;
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        color: white;
        border-radius: 1rem;
        margin-bottom: 2rem;
        box-shadow: var(--shadow-lg);
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .welcome-message::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1" fill="rgba(255,255,255,0.2)"/></pattern></defs><rect width="100" height="100" fill="url(%23dots)"/></svg>');
        opacity: 0.4;
    }
    
    .welcome-message p {
        position: relative;
        z-index: 1;
        line-height: 1.6;
    }
    
    /* Professional sidebar styling */
    .sidebar-content {
        padding: 1.5rem;
    }
    
    .sidebar-section {
        background: var(--card-bg);
        padding: 1.5rem;
        border-radius: 0.75rem;
        margin-bottom: 1.5rem;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border-color);
    }
    
    .sidebar-section h3 {
        color: var(--primary-color);
        font-weight: 600;
        margin-bottom: 1rem;
        font-size: 1.1rem;
    }
    
    /* Professional button styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--secondary-color) 0%, var(--accent-color) 100%);
        color: white;
        border: none;
        border-radius: 0.75rem;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: var(--shadow-sm);
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-transform: none;
        letter-spacing: 0.025em;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        transform: translateY(-2px);
        box-shadow: var(--shadow-md);
        border-color: var(--accent-color);
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: var(--shadow-sm);
    }
    
    /* Professional chat input styling */
    .stChatInput > div > div > input {
        border-radius: 1rem;
        border: 2px solid var(--border-color);
        padding: 1rem 1.5rem;
        font-size: 1rem;
        background: var(--card-bg);
        transition: all 0.3s ease;
        box-shadow: var(--shadow-sm);
    }
    
    .stChatInput > div > div > input:focus {
        border-color: var(--secondary-color);
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
        outline: none;
    }
    
    .stChatInput > div > div > input::placeholder {
        color: var(--text-secondary);
        font-style: italic;
    }
    
    /* Professional prototype notice styling */
    .prototype-notice {
        position: fixed;
        bottom: 30px;
        right: 30px;
        background: var(--dark-bg);
        color: white;
        padding: 12px 20px;
        border-radius: 2rem;
        font-size: 0.8rem;
        font-weight: 500;
        z-index: 9999;
        backdrop-filter: blur(20px);
        border: 1px solid var(--border-color);
        box-shadow: var(--shadow-lg);
        display: flex;
        align-items: center;
        gap: 8px;
        transition: all 0.3s ease;
    }
    
    .prototype-notice:hover {
        transform: translateY(-2px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
    }
    
    .prototype-notice a {
        color: var(--accent-color);
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .prototype-notice a:hover {
        color: white;
        text-decoration: underline;
    }
    
    /* Professional footer styling */
    .professional-footer {
        margin-top: 3rem;
        padding: 2rem 0;
        background: var(--light-bg);
        border-top: 1px solid var(--border-color);
        text-align: center;
        color: var(--text-secondary);
        font-size: 0.9rem;
    }
    
    .footer-content {
        max-width: 1200px;
        margin: 0 auto;
        padding: 0 2rem;
    }
    
    .footer-links {
        display: flex;
        justify-content: center;
        gap: 2rem;
        margin-top: 1rem;
    }
    
    .footer-links a {
        color: var(--text-secondary);
        text-decoration: none;
        transition: color 0.3s ease;
    }
    
    .footer-links a:hover {
        color: var(--secondary-color);
    }
    
    /* Professional metrics styling */
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        background: var(--card-bg);
        padding: 1.5rem;
        border-radius: 0.75rem;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border-color);
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-md);
        border-color: var(--accent-color);
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: var(--primary-color);
        margin-bottom: 0.5rem;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: var(--text-secondary);
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def initialize_chatbot():
    """Initialize the chatbot (cached for performance)"""
    document_paths = [
        "c:\\Users\\Shakti\\Downloads\\nova ai\\nova_faq_dataset.pdf",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\solar_system_improved.json",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\earth_geography_improved.json",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\novaspark_improved.json",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\product_launches_improved.json",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\chatbot_dataset_improved.json",
        "c:\\Users\\Shakti\\Downloads\\nova ai\\school_timetable_improved.json"
    ]
    
    chatbot = SimpleNoveChatbot()
    
    if chatbot.initialize(document_paths):
        return chatbot
    else:
        st.error("❌ Failed to initialize chatbot. Please check the document paths.")
        return None

def main():
    """Main Streamlit app"""
    # Enhanced header with gradient background
    st.markdown("""
    <div class="main-header">
        <h1>🤖 Nove - Nova's Enhanced Virtual Assistant</h1>
        <p>Your intelligent assistant for NovaSpark AI, Earth Sciences, Solar System, and School Information</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        with st.spinner("🚀 Initializing Nove... This may take a few moments on first run..."):
            st.session_state.chatbot = initialize_chatbot()
            st.session_state.messages = []
    
    chatbot = st.session_state.chatbot
    
    # Professional sidebar with enhanced analytics
    with st.sidebar:
        st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
        
        # Professional metrics section
        if chatbot:
            stats = chatbot.vector_store.get_stats()
            st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
            st.markdown('<h3>📊 System Metrics</h3>', unsafe_allow_html=True)
            
            # Create professional metrics grid
            st.markdown("""
            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-value">{}</div>
                    <div class="metric-label">Documents</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{}</div>
                    <div class="metric-label">Dimensions</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">7</div>
                    <div class="metric-label">Datasets</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">100%</div>
                    <div class="metric-label">Uptime</div>
                </div>
            </div>
            """.format(
                stats.get('total_documents', 'N/A'),
                stats.get('embedding_dimension', 'N/A')
            ), unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # About section
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<h3>📚 About Nove</h3>', unsafe_allow_html=True)
        st.markdown("""
        **Nove** is Nova's Enhanced Virtual Assistant, powered by advanced RAG (Retrieval-Augmented Generation) technology.
        
        **Knowledge Base:**
        - 🏢 NovaSpark AI company info
        - 🤖 Product documentation
        - 🌍 Earth sciences data
        - 🪐 Solar system information
        - 🏫 School timetable & education
        - 💬 FAQ and news articles
        
        **Capabilities:**
        - 🔍 Semantic search
        - 🧠 Context-aware responses
        - 📚 Source attribution
        - 🎯 Multi-domain expertise
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # System information section
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<h3>⚙️ System Information</h3>', unsafe_allow_html=True)
        
        if chatbot:
            stats = chatbot.vector_store.get_stats()
            st.markdown(f"""
            <div class="stats-card">
                <strong>🤖 Model:</strong> {stats.get('model_name', 'N/A')}
            </div>
            <div class="stats-card">
                <strong>🔍 Index Type:</strong> {stats.get('index_type', 'N/A')}
            </div>
            <div class="stats-card">
                <strong>� Status:</strong> <span style="color: var(--success-color);">● Active</span>
            </div>
            <div class="stats-card">
                <strong>⚡ Response Time:</strong> < 2s
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Quick actions section
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown('<h3>💡 Quick Actions</h3>', unsafe_allow_html=True)
        
        # Organize questions by category
        question_categories = {
            "🏢 NovaSpark AI": [
                "What is NovaSpark AI?",
                "Tell me about SupportBot Pro",
                "How does LeadSpark work?"
            ],
            "🌍 Earth Sciences": [
                "What are Earth's climate zones?",
                "How does the water cycle work?",
                "What are the main types of pollution?"
            ],
            "🪐 Solar System": [
                "Which planet has the most moons?",
                "What is the Great Red Spot?",
                "How far is Mars from Earth?"
            ],
            "🏫 School Information": [
                "What is Greenwood Public School?",
                "Who teaches Grade 8?",
                "What are the school working days?"
            ]
        }
        
        for category, questions in question_categories.items():
            st.markdown(f"<span class='category-pill'>{category}</span>", unsafe_allow_html=True)
            for question in questions:
                if st.button(question, key=f"sample_{question}"):
                    st.session_state.current_question = question
            st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Main chat interface
    if not chatbot:
        st.error("Chatbot is not initialized. Please check your document paths.")
        return
    
    # Professional chat interface with timestamps
    if not st.session_state.messages:
        welcome_msg = chatbot.get_welcome_message()
        st.markdown(f'<div class="welcome-message">{welcome_msg}</div>', unsafe_allow_html=True)
    else:
        for i, message in enumerate(st.session_state.messages):
            timestamp = message.get("timestamp", "")
            if message["role"] == "user":
                st.markdown(f'''
                <div class="chat-message user-message">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                        <strong>👤 You</strong>
                        <small style="color: var(--text-secondary); font-size: 0.8rem;">{timestamp}</small>
                    </div>
                    <div style="color: var(--text-primary); line-height: 1.6;">{message["content"]}</div>
                </div>
                ''', unsafe_allow_html=True)
            else:
                # Handle sources separately to avoid f-string nesting issues
                sources_html = ""
                if message.get("sources"):
                    source_list = ", ".join([f"{os.path.basename(s.get('source', 'Unknown'))} ({s.get('type', 'Unknown')})" for s in message["sources"]])
                    sources_html = f'<div class="source-info">Sources: {source_list}</div>'
                
                st.markdown(f'''
                <div class="chat-message bot-message">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                        <strong>🤖 Nove</strong>
                        <small style="color: var(--text-secondary); font-size: 0.8rem;">{timestamp}</small>
                    </div>
                    <div style="color: var(--text-primary); line-height: 1.6;">{message["content"]}</div>
                    {sources_html}
                </div>
                ''', unsafe_allow_html=True)
    
    # Enhanced chat input with better placeholder
    user_input = st.chat_input("Ask me anything about NovaSpark AI, Earth sciences, Solar System, or School Information...")
    
    # Handle sample question buttons
    if 'current_question' in st.session_state:
        user_input = st.session_state.current_question
        del st.session_state.current_question
    
    if user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M")
        
        # Add user message to chat history with timestamp
        st.session_state.messages.append({
            "role": "user", 
            "content": user_input,
            "timestamp": current_time
        })
        
        # Generate bot response
        with st.spinner("🤔 Processing your query..."):
            result = chatbot.chat(user_input)
        
        # Add bot response to chat history with timestamp
        st.session_state.messages.append({
            "role": "assistant", 
            "content": result["response"],
            "sources": result["sources"],
            "timestamp": current_time
        })
        
        # Rerun to display the new messages
        st.rerun()
    
    # Dataset preview section
    with st.expander("📂 Dataset Preview", expanded=False):
        st.markdown("### Available Knowledge Base Datasets")
        
        dataset_info = [
            {
                "name": "NovaSpark AI FAQ",
                "file": "nova_faq_dataset.pdf",
                "type": "PDF",
                "description": "Company information, products, and services",
                "icon": "🏢"
            },
            {
                "name": "Solar System Data",
                "file": "solar_system_improved.json",
                "type": "JSON",
                "description": "Planetary information and astronomical data",
                "icon": "🪐"
            },
            {
                "name": "Earth Geography",
                "file": "earth_geography_improved.json",
                "type": "JSON",
                "description": "Climate zones, geography, and environmental data",
                "icon": "🌍"
            },
            {
                "name": "NovaSpark Products",
                "file": "novaspark_improved.json",
                "type": "JSON",
                "description": "Product documentation and features",
                "icon": "🤖"
            },
            {
                "name": "Product Launches",
                "file": "product_launches_improved.json",
                "type": "JSON",
                "description": "Product releases and announcements",
                "icon": "🚀"
            },
            {
                "name": "Chatbot Dataset",
                "file": "chatbot_dataset_improved.json",
                "type": "JSON",
                "description": "General Q&A and conversational data",
                "icon": "💬"
            },
            {
                "name": "School Timetable",
                "file": "school_timetable_improved.json",
                "type": "JSON",
                "description": "Greenwood Public School information and schedules",
                "icon": "🏫"
            }
        ]
        
        # Create cards for each dataset
        cols = st.columns(3)
        for i, dataset in enumerate(dataset_info):
            with cols[i % 3]:
                st.markdown(f"""
                <div style="border: 1px solid #e0e0e0; border-radius: 0.5rem; padding: 1rem; margin-bottom: 1rem; background-color: #f9f9f9;">
                    <h4>{dataset['icon']} {dataset['name']}</h4>
                    <p><strong>Type:</strong> {dataset['type']}</p>
                    <p><strong>File:</strong> <code>{dataset['file']}</code></p>
                    <p style="font-size: 0.9rem; color: #666;">{dataset['description']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Enhanced chat controls
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
    
    with col2:
        if st.button("📊 Export Chat"):
            if st.session_state.messages:
                chat_export = "\n".join([f"{msg['role']}: {msg['content']}" for msg in st.session_state.messages])
                st.download_button(
                    label="💾 Download Chat",
                    data=chat_export,
                    file_name="chat_export.txt",
                    mime="text/plain"
                )
    
    with col3:
        st.markdown("<small>💡 Tip: Use the sample questions or type your own query!</small>", unsafe_allow_html=True)
    
    # Professional footer
    st.markdown("""
    <div class="professional-footer">
        <div class="footer-content">
            <p><strong>Nove - Nova's Enhanced Virtual Assistant</strong></p>
            <p>Professional AI-powered knowledge management system</p>
            <div class="footer-links">
                <a href="https://github.com/Shakti-31" target="_blank">GitHub</a>
                <a href="#">Documentation</a>
                <a href="#">API</a>
                <a href="#">Support</a>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Add prototype notice
    st.markdown("""
    <div class="prototype-notice">
        🚀 Prototype | <a href="https://github.com/Shakti-31" target="_blank">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
