"""
Streamlit web interface for RAG Q&A System
"""

import streamlit as st
import streamlit.components.v1 as components
import os
import secrets
from config import Config

# Validate configuration early and show error if needed
try:
    Config.validate()
except ValueError as e:
    st.error(f"🚨 Configuration Error: {e}")
    st.stop()

from src.qa_chain import QAChain
from src.vector_store import VectorStore
from src.auth_db import init_db, register_user, authenticate_user, create_session, get_user_by_session


# Page configuration
st.set_page_config(
    page_title="Knowledge Hub - AI Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Hide Streamlit top toolbar (Deploy button and menu) */
    [data-testid="stToolbar"] {
        display: none !important;
    }
    
    header[data-testid="stHeader"] {
        display: none !important;
    }
    
    .stDeployButton {
        display: none !important;
    }
    
    /* Hide "Made with Streamlit" footer */
    footer {
        display: none !important;
    }
    
    /* Ensure Streamlit sidebar toggle (chevron) is always visible */
    [data-testid="collapsedControl"] {
        display: block !important;
        opacity: 1 !important;
        z-index: 9999 !important;
        left: 0 !important;
        top: 0 !important;
        background: none !important;
    }
    
    /* Smooth page transitions */
    .stApp {
        animation: fadeIn 0.4s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Enhanced chat message styling */
    [data-testid="stChatMessage"] {
        background: rgba(30, 30, 46, 0.6) !important;
        border-radius: 16px !important;
        padding: 1rem 1.25rem !important;
        margin: 0.5rem 0 !important;
        border: 1px solid rgba(99, 102, 241, 0.15) !important;
        animation: messageSlide 0.3s ease-out;
    }
    
    @keyframes messageSlide {
        from { opacity: 0; transform: translateX(-10px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    /* User message styling */
    [data-testid="stChatMessage"][data-testid*="user"] {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(139, 92, 246, 0.1) 100%) !important;
        border-left: 3px solid #6366f1 !important;
    }
    
    /* Assistant message styling */
    [data-testid="stChatMessage"][data-testid*="assistant"] {
        background: rgba(30, 30, 46, 0.8) !important;
        border-left: 3px solid #10b981 !important;
    }
    
    /* Chat input styling */
    [data-testid="stChatInput"] {
        border-radius: 24px !important;
        overflow: hidden;
    }
    
    [data-testid="stChatInput"] textarea {
        border-radius: 24px !important;
        background: rgba(30, 30, 46, 0.9) !important;
        border: 2px solid rgba(99, 102, 241, 0.3) !important;
        padding: 1rem 1.5rem !important;
        font-size: 1rem !important;
        transition: border-color 0.2s, box-shadow 0.2s !important;
    }
    
    [data-testid="stChatInput"] textarea:focus {
        border-color: #6366f1 !important;
        box-shadow: 0 0 20px rgba(99, 102, 241, 0.2) !important;
    }
    
    /* Button hover effects */
    .stButton > button {
        transition: all 0.2s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.3) !important;
    }
    
    /* Expander styling */
    [data-testid="stExpander"] {
        background: rgba(30, 30, 46, 0.5) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(99, 102, 241, 0.2) !important;
    }
    
    /* Success/Error message styling */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 12px !important;
        animation: slideDown 0.3s ease-out;
    }
    
    @keyframes slideDown {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: rgba(30, 30, 46, 0.5);
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
    }

    /* Force dark mode regardless of system/browser settings */
    html, body, :root {
        color-scheme: dark !important;
        background: #0f0f23 !important;
        background-color: #0f0f23 !important;
    }

    @media (prefers-color-scheme: light), (prefers-color-scheme: dark) {
        html, body, :root, .stApp, .main, .block-container, .element-container, .stElementContainer {
            background: #0f0f23 !important;
            background-color: #0f0f23 !important;
            color: #e3e3e3 !important;
        }
    }

    /* Force sidebar and all Streamlit cards to dark background */
    .stSidebar, .css-1d391kg, .css-1lcbmhc, .css-17eq0hr, .st-emotion-cache-1d391kg, .st-emotion-cache-1lcbmhc, .st-emotion-cache-17eq0hr {
        background: #1e1e2e !important;
        background-color: #1e1e2e !important;
        color: #e3e3e3 !important;
        box-shadow: none !important;
    }

    /* Force all Streamlit card backgrounds to dark */
    .stCard, .st-emotion-cache-13k62yr, .st-emotion-cache-1r6slb0, .st-emotion-cache-1v0mbdj, .st-emotion-cache-1r6slb0, .st-emotion-cache-1v0mbdj {
        background: #23233a !important;
        background-color: #23233a !important;
        color: #e3e3e3 !important;
        box-shadow: none !important;
    }

    /* Remove any light backgrounds from sidebar and cards */
    .stSidebar [data-testid="stVerticalBlock"],
    .stSidebar [data-testid="stHorizontalBlock"],
    .stSidebar [data-testid^="stBlock"] {
        background: #1e1e2e !important;
        background-color: #1e1e2e !important;
        color: #e3e3e3 !important;
    }
    @import url('https://fonts.googleapis.com/css2?family=Google+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Reset and base styles */
    * {
        box-sizing: border-box;
    }
    
    /* Force dark mode for entire app with responsive container */
    .stApp, .main, .block-container, .element-container, .stElementContainer {
        background-color: #0f0f23 !important;
        color: #e3e3e3 !important;
        font-family: 'Google Sans', sans-serif !important;
    }

    /* Remove unwanted background from Streamlit element containers */
    .stApp .stElementContainer, .stApp .element-container, .stApp .st-emotion-cache-3pwa5w, .stApp .ek2vi381 {
        background: transparent !important;
        background-color: transparent !important;
        background-image: none !important;
        box-shadow: none !important;
    }
    }
    
    .stApp {
        background: #0f0f23 !important;
        min-height: 100vh;
    }
    
    /* Responsive main container */
    .main .block-container {
        padding: 1rem 1rem 2rem 1rem !important;
        max-width: 1200px !important;
        margin: 0 auto !important;
    }
    
    @media (min-width: 768px) {
        .main .block-container {
            padding: 2rem 2rem 3rem 2rem !important;
        }
    }
    
    @media (min-width: 1024px) {
        .main .block-container {
            padding: 2.5rem 3rem 4rem 3rem !important;
        }
    }
    
    /* Enhanced header with responsive design */
    .main-header {
        background: linear-gradient(135deg, #1a73e8 0%, #8ab4f8 50%, #aecbfa 100%);
        padding: 1.5rem;
        border-radius: 20px;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(26, 115, 232, 0.25);
        color: white;
        border: 1px solid rgba(171, 203, 250, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    @media (min-width: 768px) {
        .main-header {
            padding: 2.5rem;
            margin-bottom: 2rem;
            border-radius: 24px;
        }
    }
    
    .main-header::after {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: shimmer 3s ease-in-out infinite;
    }
    
    @keyframes shimmer {
        0%, 100% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        50% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .main-header h1 {
        margin: 0;
        font-weight: 600;
        font-size: clamp(1.8rem, 4vw, 2.8rem);
        color: white;
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.95;
        font-size: clamp(1rem, 2.5vw, 1.3rem);
        color: rgba(255, 255, 255, 0.9);
        position: relative;
        z-index: 1;
    }
    
    /* Sidebar: darker, wider, sticky, glassmorphism */
    .css-1d391kg, .css-1lcbmhc, .css-17eq0hr {
        background: rgba(18, 20, 34, 0.92) !important;
        border-right: 2px solid #23233a !important;
        padding: 2.8rem 2.2rem 2.8rem 2.2rem !important;
        min-width: 420px !important;
        max-width: 480px !important;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        gap: 2.5rem;
        position: sticky;
        top: 0;
        height: 100vh;
        z-index: 10;
        box-shadow: 0 12px 48px 0 rgba(31, 38, 135, 0.22);
        backdrop-filter: blur(18px) saturate(1.2);
        border-radius: 2.5rem 0 0 2.5rem;
    }

    /* Sidebar room list: clickable, hover, active, icons */
    .room-list {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        margin-bottom: 1.2rem;
    }
    .room-list .room-item {
        display: flex;
        align-items: center;
        gap: 0.7rem;
        padding: 0.7rem 1rem;
        border-radius: 1.2rem;
        font-weight: 600;
        font-size: 1.05rem;
        color: #aecbfa;
        background: transparent;
        cursor: pointer;
        transition: background 0.18s, transform 0.12s;
        border: 2px solid transparent;
        box-shadow: none;
    }
    .room-list .room-item.active {
        background: linear-gradient(135deg, #388bff 0%, #5eaaff 100%);
        color: #fff;
        border: 2px solid #aecbfa;
        box-shadow: 0 4px 16px rgba(26, 115, 232, 0.22);
        transform: scale(1.04);
    }
    .room-list .room-item:hover {
        background: rgba(26, 115, 232, 0.12);
        color: #fff;
        transform: scale(1.03);
    }

    /* Create Room button: move up, FAB style */
    .stSidebar .stButton > button {
        width: 100% !important;
        border-radius: 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        margin: 0.5rem 0 1.2rem 0 !important;
        padding: 1rem 0 !important;
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%) !important;
        color: #fff !important;
        box-shadow: 0 4px 16px rgba(26, 115, 232, 0.18);
        transition: background 0.2s, transform 0.12s;
    }
    .stSidebar .stButton > button:hover {
        background: linear-gradient(135deg, #1557b0 0%, #1a73e8 100%) !important;
        transform: scale(1.03);
    }

    /* Sidebar section divider */
    .stSidebar .sidebar-divider {
        border: none;
        border-top: 1px solid #23233a;
        margin: 1.5rem 0 1.2rem 0;
    }

    /* Chat area: reduce dead space, card effect, quick action chips */
    .chat-container {
        background: rgba(30, 30, 46, 0.85) !important;
        padding: 1.2rem 2.2rem 1.2rem 2.2rem !important;
        border-radius: 2rem !important;
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.22);
        margin-bottom: 1.2rem !important;
        border: 1.5px solid #23233a;
        backdrop-filter: blur(18px) saturate(1.2);
        min-height: 120px;
        transition: box-shadow 0.18s;
    }

    /* Chat input: card, shadow, placeholder */
    .stChatInput > div {
        background: #23233a !important;
        border: 2px solid #3c3c54 !important;
        border-radius: 2rem !important;
        color: #e3e3e3 !important;
        font-size: 1.1rem !important;
        box-shadow: 0 6px 24px rgba(26, 115, 232, 0.18);
        padding: 0.5rem 1.2rem !important;
        margin-top: 0.5rem !important;
        transition: box-shadow 0.18s;
    }

    /* Quick action chips */
    .quick-action-chips {
        display: flex;
        gap: 0.7rem;
        margin: 0.7rem 0 0.2rem 0;
    }
    .quick-action-chip {
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%);
        color: #fff;
        border-radius: 1.2rem;
        padding: 0.4rem 1.1rem;
        font-size: 0.98rem;
        font-weight: 600;
        cursor: pointer;
        box-shadow: 0 2px 8px rgba(26, 115, 232, 0.10);
        border: none;
        transition: background 0.18s, transform 0.12s;
    }
    .quick-action-chip:hover {
        background: linear-gradient(135deg, #1557b0 0%, #1a73e8 100%);
        transform: scale(1.05);
    }

    /* Avatar greeting */
    .avatar-greeting {
        display: flex;
        align-items: center;
        gap: 0.7rem;
        font-size: 1.1rem;
        font-weight: 600;
        color: #aecbfa;
        margin-bottom: 1.2rem;
        margin-top: 0.2rem;
    }

    /* Typography hierarchy */
    .main-header h1 {
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        color: #fff !important;
        margin-bottom: 0.2rem !important;
        letter-spacing: -0.01em;
        text-shadow: 0 2px 12px #388bff44;
    }
    .main-header h2, .chat-container h2 {
        font-size: 1.35rem !important;
        font-weight: 700 !important;
        color: #5eaaff !important;
        margin-bottom: 0.5rem !important;
        margin-top: 0 !important;
        letter-spacing: 0.01em;
        text-shadow: 0 1px 8px #388bff22;
    }
    .main-header p, .chat-container p {
        font-size: 1.05rem !important;
        color: #bfc7d5 !important;
        font-weight: 400 !important;
        margin-top: 0 !important;
    }

    /* Sidebar section headers */
    .stSidebar h2, .stSidebar h3 {
        margin-bottom: 0.7rem !important;
        margin-top: 0 !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        color: #aecbfa !important;
        letter-spacing: 0.01em;
    }

    /* Sidebar cards and workspace */
    .stSidebar .active-workspace-card {
        background: linear-gradient(135deg, #388bff 0%, #5eaaff 100%) !important;
        color: white !important;
        border-radius: 2rem !important;
        box-shadow: 0 8px 32px rgba(26, 115, 232, 0.22);
        padding: 1.4rem 1.6rem 1.1rem 1.6rem !important;
        margin-bottom: 1.1rem !important;
        font-size: 1.12rem !important;
        font-weight: 700 !important;
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        border: 1.5px solid #aecbfa;
        backdrop-filter: blur(8px) saturate(1.1);
    }
    .stSidebar .active-workspace-card .current-room-label {
        color: #e3e3e3 !important;
        font-size: 0.85rem !important;
        font-weight: 400 !important;
        margin-top: 0.2rem !important;
    }

    /* Sidebar selectbox and input */
    .stSidebar .stSelectbox, .stSidebar .stTextInput {
        margin-bottom: 0.7rem !important;
    }
    .stSidebar .stSelectbox > div > div, .stSidebar .stTextInput > div > div > input {
        min-height: 44px !important;
        font-size: 1rem !important;
        border-radius: 10px !important;
    }

    /* Sidebar create room button */
    .stSidebar .stButton > button {
        width: 100% !important;
        border-radius: 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        margin: 0.5rem 0 1.2rem 0 !important;
        padding: 1rem 0 !important;
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%) !important;
        color: #fff !important;
        box-shadow: 0 4px 16px rgba(26, 115, 232, 0.18);
        transition: background 0.2s, transform 0.12s;
    }
    .stSidebar .stButton > button:hover {
        background: linear-gradient(135deg, #1557b0 0%, #1a73e8 100%) !important;
        transform: scale(1.06);
        box-shadow: 0 8px 32px rgba(26, 115, 232, 0.22);
    }

    /* Sidebar section divider */
    .stSidebar .sidebar-divider {
        border: none;
        border-top: 1px solid #23233a;
        margin: 1.5rem 0 1.2rem 0;
    }
    
    @media (max-width: 768px) {
        .css-1d391kg {
            width: 100% !important;
        }
    }
    
    /* All sidebar text styling */
    .css-1d391kg *, .css-1lcbmhc *, .css-17eq0hr * {
        color: #e3e3e3 !important;
        font-family: 'Google Sans', sans-serif !important;
    }
    
    .css-1d391kg h1, .css-1d391kg h2, .css-1d391kg h3, .css-1d391kg h4 {
        color: #aecbfa !important;
        font-weight: 600 !important;
        margin: 0.5rem 0 !important;
    }
    
    /* Enhanced room cards with better spacing */
    .room-card {
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%) !important;
        color: white !important;
        padding: 1rem 1.2rem;
        border-radius: 16px;
        margin: 0.75rem 0;
        box-shadow: 0 6px 24px rgba(26, 115, 232, 0.3);
        border: 1px solid rgba(171, 203, 250, 0.3);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    
    .room-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.5s;
    }
    
    .room-card:hover::before {
        left: 100%;
    }
    
    .room-card:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 12px 40px rgba(26, 115, 232, 0.4);
        background: linear-gradient(135deg, #1557b0 0%, #1a73e8 100%) !important;
    }
    
    .room-card h4, .room-card p {
        color: white !important;
        margin: 0.25rem 0;
        position: relative;
        z-index: 1;
    }
    
    .room-card h4 {
        font-weight: 600;
        font-size: 1rem;
    }
    
    .room-card p {
        font-weight: 400;
        opacity: 0.9;
        font-size: 0.9rem;
    }
    
    /* Enhanced metric cards */
    .metric-card {
        background: rgba(26, 115, 232, 0.08) !important;
        padding: 1rem 1.2rem;
        border-radius: 16px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
        border: 1px solid rgba(171, 203, 250, 0.15);
        margin: 0.75rem 0;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        backdrop-filter: blur(10px);
    }
    
    .metric-card h4 {
        color: #aecbfa !important;
        margin: 0 0 0.5rem 0 !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
    }
    
    .metric-card p {
        color: #e3e3e3 !important;
        margin: 0 !important;
        font-size: 0.95rem !important;
        font-weight: 400 !important;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        background: rgba(26, 115, 232, 0.12) !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
    }
    
    /* Responsive chat container */
    .chat-container {
        background: #1e1e2e !important;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        margin-bottom: 2rem;
        border: 1px solid #3c3c54;
        backdrop-filter: blur(10px);
    }
    
    @media (min-width: 768px) {
        .chat-container {
            padding: 2.5rem;
        }
    }
    
    .chat-container h3 {
        color: #aecbfa !important;
        font-weight: 600;
        margin: 0 0 0.5rem 0;
        font-size: clamp(1.2rem, 3vw, 1.5rem);
    }
    
    .chat-container p {
        color: #9aa0a6 !important;
        margin: 0;
        font-size: clamp(0.9rem, 2vw, 1.1rem);
    }
    
    /* Enhanced responsive chat messages */
    .stChatMessage {
        background: transparent !important;
        border: none !important;
        margin: 1.2rem 0 !important;
        animation: slideIn 0.3s ease-out;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* User messages with improved responsiveness */
    .stChatMessage[data-testid="user-message"] {
        display: flex;
        justify-content: flex-end;
        margin-bottom: 1rem !important;
    }
    
    .stChatMessage[data-testid="user-message"] > div {
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%) !important;
        color: white !important;
        border-radius: 20px 20px 6px 20px !important;
        padding: 1rem 1.4rem !important;
        margin: 0 !important;
        max-width: min(85%, 600px) !important;
        min-width: 120px !important;
        box-shadow: 0 6px 24px rgba(26, 115, 232, 0.3) !important;
        border: 1px solid rgba(171, 203, 250, 0.3) !important;
        word-wrap: break-word;
        font-size: clamp(0.9rem, 2vw, 1rem);
        line-height: 1.5;
    }
    
    /* Assistant messages with improved styling */
    .stChatMessage[data-testid="assistant-message"] > div {
        background: #2d2d44 !important;
        color: #e3e3e3 !important;
        border-radius: 20px 20px 20px 6px !important;
        padding: 1rem 1.4rem !important;
        margin: 0 !important;
        max-width: min(85%, 600px) !important;
        min-width: 120px !important;
        box-shadow: 0 6px 24px rgba(0, 0, 0, 0.25) !important;
        border: 1px solid #3c3c54 !important;
        word-wrap: break-word;
        font-size: clamp(0.9rem, 2vw, 1rem);
        line-height: 1.6;
    }
    
    /* Enhanced form elements with better UX */
    .stFileUploader {
        border: 2px dashed #1a73e8 !important;
        border-radius: 16px;
        padding: 2rem 1.5rem;
        background: rgba(26, 115, 232, 0.05) !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        text-align: center;
        cursor: pointer;
    }
    
    .stFileUploader:hover {
        background: rgba(26, 115, 232, 0.1) !important;
        border-color: #4285f4 !important;
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(26, 115, 232, 0.2);
    }
    
    .stFileUploader label, .stFileUploader p {
        color: #aecbfa !important;
        font-weight: 500 !important;
    }
    
    /* Enhanced responsive buttons */
    .stButton > button {
        background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%) !important;
        color: white !important;
        border-radius: 28px;
        border: 1px solid rgba(171, 203, 250, 0.3) !important;
        padding: 0.8rem 2rem;
        font-weight: 600;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        font-family: 'Google Sans', sans-serif;
        font-size: clamp(0.85rem, 2vw, 0.95rem);
        min-height: 44px;
        cursor: pointer;
        text-transform: none;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 12px 32px rgba(26, 115, 232, 0.4) !important;
        background: linear-gradient(135deg, #1557b0 0%, #1a73e8 100%) !important;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(0.98);
    }
    
    /* Responsive input fields */
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background-color: #2d2d44 !important;
        border: 2px solid #3c3c54 !important;
        border-radius: 12px !important;
        color: #e3e3e3 !important;
        font-family: 'Google Sans', sans-serif !important;
        padding: 0.75rem 1rem !important;
        font-size: clamp(0.9rem, 2vw, 1rem);
        transition: all 0.3s ease;
        min-height: 44px;
    }
    
    .stTextInput > div > div > input:focus, .stTextArea > div > div > textarea:focus {
        border-color: #1a73e8 !important;
        box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.1) !important;
        outline: none !important;
    }
    
    /* Enhanced selectbox */
    .stSelectbox > div > div {
        background-color: #2d2d44 !important;
        border: 2px solid #3c3c54 !important;
        border-radius: 12px !important;
        min-height: 44px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #1a73e8 !important;
    }
    
    .stSelectbox label, .stTextInput label, .stTextArea label {
        color: #aecbfa !important;
        font-family: 'Google Sans', sans-serif !important;
        font-weight: 500 !important;
        font-size: clamp(0.85rem, 2vw, 0.95rem);
    }
    
    /* Enhanced checkbox */
    .stCheckbox label {
        color: #e3e3e3 !important;
        font-size: clamp(0.9rem, 2vw, 1rem);
        cursor: pointer;
    }
    
    /* Enhanced status messages */
    .stSuccess, .stInfo, .stWarning, .stError {
        border-radius: 12px !important;
        padding: 1rem 1.2rem !important;
        margin: 1rem 0 !important;
        font-weight: 500 !important;
        backdrop-filter: blur(10px);
    }
    
    .stSuccess {
        background: linear-gradient(90deg, #137333 0%, #1a73e8 100%) !important;
        color: white !important;
        border: 1px solid rgba(171, 203, 250, 0.3) !important;
    }
    
    .stInfo {
        background: rgba(26, 115, 232, 0.15) !important;
        color: #aecbfa !important;
        border: 1px solid rgba(171, 203, 250, 0.3) !important;
    }
    
    .stError {
        background: rgba(234, 67, 53, 0.15) !important;
        color: #f28b82 !important;
        border: 1px solid rgba(242, 139, 130, 0.3) !important;
    }
    
    /* Responsive tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #2d2d44 !important;
        border-radius: 12px;
        padding: 0.25rem;
        gap: 0.25rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #9aa0a6 !important;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: rgba(26, 115, 232, 0.1) !important;
        color: #aecbfa !important;
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #1a73e8 !important;
        color: white !important;
    }
    
    /* Enhanced expander */
    .stExpander {
        background-color: #2d2d44 !important;
        border: 1px solid #3c3c54 !important;
        border-radius: 12px !important;
        margin: 0.5rem 0 !important;
    }
    
    /* Responsive chat input */
    .stChatInput > div {
        background-color: #2d2d44 !important;
        border: 2px solid #3c3c54 !important;
        border-radius: 28px !important;
        transition: all 0.3s ease;
        min-height: 48px;
    }
    
    .stChatInput > div:focus-within {
        border-color: #1a73e8 !important;
        box-shadow: 0 0 0 3px rgba(26, 115, 232, 0.1) !important;
    }
    
    .stChatInput input {
        background-color: transparent !important;
        color: #e3e3e3 !important;
        border: none !important;
        font-family: 'Google Sans', sans-serif !important;
        font-size: clamp(0.9rem, 2vw, 1rem);
        padding: 0.75rem 1.25rem !important;
    }
    
    /* Mobile optimizations */
    @media (max-width: 768px) {
        .stChatMessage[data-testid="user-message"] > div,
        .stChatMessage[data-testid="assistant-message"] > div {
            max-width: 90% !important;
            padding: 0.875rem 1.125rem !important;
        }
        
        .main-header {
            padding: 1.25rem !important;
        }
        
        .chat-container {
            padding: 1.25rem !important;
        }
        
        .stButton > button {
            padding: 0.75rem 1.5rem !important;
            width: 100% !important;
        }
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'qa_chain' not in st.session_state:
        st.session_state.qa_chain = None
    if 'chat_histories' not in st.session_state:
        st.session_state.chat_histories = {'General': []}
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = st.session_state.chat_histories.get('General', [])
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'session_token' not in st.session_state:
        st.session_state.session_token = None
    if 'room' not in st.session_state:
        st.session_state.room = 'General'
    if 'rooms' not in st.session_state:
        st.session_state.rooms = ['General']
    if 'processed_files' not in st.session_state:
        st.session_state.processed_files = set()


def load_token_from_browser():
    """Load and validate token from URL query params to restore session"""
    if st.session_state.get('logged_in'):
        return  # Already logged in
    
    # Get token and username from URL params
    token = st.query_params.get('session_token')
    username = st.query_params.get('username')
    
    if token and username:
        # Validate token with the database
        try:
            user_info = get_user_by_session(token)
            if user_info:
                # Valid token - restore session
                st.session_state.session_token = token
                st.session_state.username = username
                st.session_state.logged_in = True
                return  # Successfully restored session
        except Exception:
            # Token is invalid or expired - clear it
            st.query_params.clear()


def load_qa_system():
    """Load the QA system"""
    if st.session_state.qa_chain is None:
        try:
            with st.spinner("Loading Q&A system..."):
                username = st.session_state.get('username', 'default')
                room = st.session_state.get('room', 'General')
                user_chroma_dir = os.path.join('chroma_db', username, room)
                os.makedirs(user_chroma_dir, exist_ok=True)
                from src.vector_store import VectorStore
                user_vector_store = VectorStore(persist_directory=user_chroma_dir)
                user_vector_store.load_existing()
                qa = QAChain(
                    vector_store=user_vector_store,
                    llm_model=None,
                    temperature=Config.TEMPERATURE
                )
                qa.create_qa_chain()
                st.session_state.qa_chain = qa
            return True
        except Exception as e:
            st.error(f"Error loading system: {e}")
            return False
    return True


def main():
    """Main Streamlit app"""

    def login_register_ui():
        st.markdown("""
        <style>
            /* Login page specific styles */
            .login-container {
                max-width: 400px;
                margin: 2rem auto;
                padding: 2.5rem;
                background: linear-gradient(145deg, rgba(30, 30, 46, 0.95) 0%, rgba(15, 15, 35, 0.98) 100%);
                border-radius: 24px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4), 0 0 40px rgba(99, 102, 241, 0.1);
                border: 1px solid rgba(99, 102, 241, 0.2);
                backdrop-filter: blur(20px);
            }
            .login-header {
                text-align: center;
                margin-bottom: 2rem;
            }
            .login-logo {
                font-size: 4rem;
                margin-bottom: 1rem;
                animation: float 3s ease-in-out infinite;
            }
            @keyframes float {
                0%, 100% { transform: translateY(0px); }
                50% { transform: translateY(-10px); }
            }
            .login-title {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                font-size: 2.5rem;
                font-weight: 800;
                margin: 0;
                letter-spacing: -0.02em;
            }
            .login-subtitle {
                color: #9aa0a6;
                font-size: 1rem;
                margin-top: 0.5rem;
                font-weight: 400;
            }
            .feature-badges {
                display: flex;
                justify-content: center;
                gap: 0.5rem;
                flex-wrap: wrap;
                margin: 1.5rem 0;
            }
            .feature-badge {
                background: rgba(99, 102, 241, 0.15);
                color: #a5b4fc;
                padding: 0.4rem 0.8rem;
                border-radius: 20px;
                font-size: 0.75rem;
                font-weight: 500;
                border: 1px solid rgba(99, 102, 241, 0.3);
            }
            .powered-by {
                text-align: center;
                margin-top: 2rem;
                padding-top: 1.5rem;
                border-top: 1px solid rgba(255,255,255,0.1);
                color: #64748b;
                font-size: 0.8rem;
            }
            .powered-by span {
                color: #a5b4fc;
                font-weight: 600;
            }
        </style>
        
        <div class="login-header">
            <div class="login-logo">🧠</div>
            <h1 class="login-title">Knowledge Hub</h1>
            <p class="login-subtitle">Your AI-Powered Personal Knowledge Assistant</p>
            <div class="feature-badges">
                <span class="feature-badge">🔍 Smart Search</span>
                <span class="feature-badge">📄 PDF Analysis</span>
                <span class="feature-badge">💬 AI Chat</span>
                <span class="feature-badge">🔒 Secure</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            tab1, tab2 = st.tabs(["🔑 Sign In", "👤 Create Account"])
        login_success = False
        username = None
        session_token = None

        with tab1:
            login_username = st.text_input("Username", key="login_username")
            login_password = st.text_input("Password", type="password", key="login_password")
            if st.button("Login"):
                user_id = authenticate_user(login_username, login_password)
                if user_id:
                    session_token = secrets.token_hex(16)
                    create_session(user_id, session_token)
                    st.session_state.logged_in = True
                    st.session_state.username = login_username
                    st.session_state.session_token = session_token
                    # Set query params to persist login in URL
                    st.query_params['session_token'] = session_token
                    st.query_params['username'] = login_username
                    st.success(f"Welcome, {login_username}!")
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        with tab2:
            reg_username = st.text_input("New Username", key="reg_username")
            reg_password = st.text_input("New Password", type="password", key="reg_password")
            if st.button("Register"):
                if register_user(reg_username, reg_password):
                    st.success("🎉 Registration successful! Please log in.")
                else:
                    st.error("Username already exists.")
        
        # Footer on login page
        st.markdown("""
        <div class="powered-by">
            Powered by <span>Gemini AI</span> & <span>ChromaDB</span><br/>
            <span style="font-size: 0.7rem; color: #4a5568;">Built with ❤️ using RAG Architecture</span>
        </div>
        """, unsafe_allow_html=True)

        return login_success


    # Run the actual app logic
    initialize_session_state()
    init_db()
    
    # Try to load token from browser localStorage on app start
    load_token_from_browser()

    # Show login/register UI only if not logged in
    if not st.session_state.get("logged_in", False):
        # Hide sidebar and show only login
        login_register_ui()
        st.stop()  # Stop execution here, don't render anything else

    # Only render main app content if logged in

    # Header with modern styling and avatar greeting
    st.markdown("""
    <div class="main-header">
        <div class="avatar-greeting">
            <span style='font-size:2.1rem;'>👋</span>
            <span>Welcome back, <strong>{}</strong>!</span>
        </div>
        <h1>🧠 Knowledge Hub</h1>
            <p>Ask anything about your documents. I'll find the answers.</p>
            <div style='display: flex; gap: 0.8rem; margin-top: 1rem; flex-wrap: wrap;'>
                <span style='background: rgba(255,255,255,0.2); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; font-weight: 500;'>📄 {} Documents</span>
                <span style='background: rgba(255,255,255,0.2); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; font-weight: 500;'>💬 {} Messages</span>
                <span style='background: rgba(255,255,255,0.2); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; font-weight: 500;'>📁 {} Rooms</span>
            </div>
        </div>
    """.format(
        st.session_state.username,
        len(os.listdir(os.path.join('documents', st.session_state.get('username', 'default'), st.session_state.get('room', 'General')))) if os.path.exists(os.path.join('documents', st.session_state.get('username', 'default'), st.session_state.get('room', 'General'))) else 0,
        len(st.session_state.chat_history),
        len(st.session_state.rooms)
    ), unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
            # Welcome Section
            st.markdown("""
            <div style='text-align: center; padding: 1.5rem 0; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 2rem;'>
                <h2 style='color: #aecbfa; margin: 0; font-size: 1.4rem; font-weight: 600;'>Knowledge Hub</h2>
                <p style='color: #9aa0a6; margin: 0.5rem 0 0 0; font-size: 0.85rem;'>Organize & Explore Your Documents</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Active Workspace Section
            st.markdown("""
            <div style='margin-bottom: 2rem;'>
                <h3 style='color: #aecbfa; font-size: 1rem; font-weight: 600; margin: 0 0 1rem 0; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>🏠</span> Active Workspace
                </h3>
                <div style='background: linear-gradient(135deg, #1a73e8 0%, #4285f4 100%); padding: 1rem; border-radius: 12px; margin-bottom: 1rem; box-shadow: 0 4px 12px rgba(26, 115, 232, 0.25);'>
                    <p style='color: white; margin: 0; font-weight: 600; font-size: 1rem;'>{}</p>
                    <p style='color: rgba(255,255,255,0.8); margin: 0.25rem 0 0 0; font-size: 0.8rem;'>Current room</p>
                </div>
            </div>
            """.format(st.session_state.room), unsafe_allow_html=True)
            
            # Room Management Section
            st.markdown("""
            <div style='margin-bottom: 2rem;'>
                <h3 style='color: #aecbfa; font-size: 1rem; font-weight: 600; margin: 0 0 1rem 0; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>📁</span> Manage Rooms
                </h3>
            </div>
            """, unsafe_allow_html=True)
            
            selected_room = st.selectbox(
                "Switch Room", 
                st.session_state.rooms, 
                index=st.session_state.rooms.index(st.session_state.room) if st.session_state.room in st.session_state.rooms else 0,
                label_visibility="collapsed"
            )
            
            col1, col2 = st.columns([2, 1])
            with col1:
                new_room = st.text_input(
                    "New Room", 
                    key="new_room", 
                    placeholder="Enter room name...",
                    label_visibility="collapsed"
                )
            with col2:
                st.markdown("<div style='margin-top: 1.75rem;'></div>", unsafe_allow_html=True)
            if 'file_uploader_key' not in st.session_state:
                st.session_state.file_uploader_key = 0
            def reset_file_uploader():
                st.session_state.file_uploader_key += 1
            if st.button("➕ Create Room", use_container_width=True) and new_room:
                if new_room not in st.session_state.rooms:
                    st.session_state.rooms.append(new_room)
                    st.session_state.room = new_room
                    if new_room not in st.session_state.chat_histories:
                        st.session_state.chat_histories[new_room] = []
                    st.session_state.chat_history = st.session_state.chat_histories[new_room]
                    st.session_state.processed_files = set()
                    reset_file_uploader()
                    st.success(f"🎉 Room '{new_room}' created! Start uploading documents.")
                    st.balloons()
            if selected_room != st.session_state.room:
                # Save current room's chat history
                st.session_state.chat_histories[st.session_state.room] = st.session_state.chat_history
                st.session_state.room = selected_room
                # Restore selected room's chat history
                st.session_state.chat_history = st.session_state.chat_histories.get(selected_room, [])
                st.session_state.processed_files = set()
                st.session_state.qa_chain = None
                reset_file_uploader()
                load_qa_system()
                st.toast(f"📁 Switched to '{selected_room}'", icon="✨")
            # Document Upload Section + status
            doc_dir = os.path.join('documents', st.session_state.get('username', 'default'), st.session_state.get('room', 'General'))
            uploaded_files = []
            if os.path.exists(doc_dir):
                uploaded_files = [f for f in os.listdir(doc_dir) if os.path.isfile(os.path.join(doc_dir, f))]
            last_uploaded = uploaded_files[-1] if uploaded_files else None
            st.markdown("""
            <div style='margin: 2rem 0;'>
                <h3 style='color: #aecbfa; font-size: 1rem; font-weight: 600; margin: 0 0 1rem 0; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>📄</span> Add Documents
                </h3>
                <div style='background: rgba(26, 115, 232, 0.1); padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem; border-left: 3px solid #1a73e8;'>
                    <p style='color: #aecbfa; margin: 0; font-size: 0.85rem; font-weight: 500;'>Uploading to: <span style='color: white;'>{}</span></p>
                </div>
                <div style='margin-top:0.5rem; color:#bfc7d5; font-size:0.92rem;'>
                    <span>📑 <strong>{}</strong> documents uploaded</span>
                    {}
                </div>
            </div>
            """.format(
                st.session_state.room,
                len(uploaded_files),
                f"<span style='margin-left:1rem;'>Last: <strong>{last_uploaded}</strong></span>" if last_uploaded else ""
            ), unsafe_allow_html=True)
            uploaded_file = st.file_uploader(
                "Choose Document", 
                type=["pdf", "txt"], 
                key=st.session_state.file_uploader_key, 
                help="Upload PDF or TXT files",
                label_visibility="collapsed"
            )
            if uploaded_file is not None:
                file_key = f"{st.session_state.username}_{st.session_state.room}_{uploaded_file.name}"
                if file_key not in st.session_state.processed_files:
                    with st.spinner(f"Processing and ingesting '{uploaded_file.name}'..."):
                        username = st.session_state.get('username', 'default')
                        room = st.session_state.get('room', 'General')
                        user_docs_dir = os.path.join('documents', username, room)
                        os.makedirs(user_docs_dir, exist_ok=True)
                        save_path = os.path.join(user_docs_dir, uploaded_file.name)
                        # Save file
                        with open(save_path, "wb") as f:
                            f.write(uploaded_file.getbuffer())
                        st.success(f"📁 Uploaded '{uploaded_file.name}' successfully!")
                        # --- Auto-ingest the uploaded file ---
                        from src.document_loader import DocumentLoader
                        loader = DocumentLoader(documents_dir=user_docs_dir)
                        if uploaded_file.name.lower().endswith('.pdf'):
                            docs = loader.load_pdf(save_path)
                        else:
                            docs = loader.load_text(save_path)
                        if docs:
                            chunks = loader.split_documents(docs)
                            # Add to vector store
                            if st.session_state.qa_chain and hasattr(st.session_state.qa_chain, 'vector_store'):
                                vs = st.session_state.qa_chain.vector_store
                                try:
                                    vs.add_documents(chunks)
                                    st.success(f"✨ '{uploaded_file.name}' is now searchable! Ask me anything about it.")
                                    st.session_state.processed_files.add(file_key)
                                    st.balloons()  # Celebration effect!
                                except Exception as e:
                                    st.error(f"❌ Failed to index: {e}")
                            else:
                                st.warning("⏳ Vector store loading... Please refresh and try again.")
                        else:
                            st.error("❌ Could not process document. Check the format.")
                else:
                    st.info(f"✓ '{uploaded_file.name}' is already ready for Q&A!")
            # Chat Settings Section
            st.markdown("""
            <div style='margin: 2rem 0;'>
                <h3 style='color: #aecbfa; font-size: 1rem; font-weight: 600; margin: 0 0 1rem 0; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>⚙️</span> Chat Settings
                </h3>
            </div>
            """, unsafe_allow_html=True)
            
            show_sources = st.checkbox("📚 Show source references", value=True)
            
            # Action Buttons Section
            st.markdown("""
            <div style='margin: 2rem 0;'>
                <h3 style='color: #aecbfa; font-size: 1rem; font-weight: 600; margin: 0 0 1rem 0; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>🔧</span> Quick Actions
                </h3>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🧹 Clear", help="Clear chat history", use_container_width=True):
                    st.session_state.chat_history = []
                    st.session_state.chat_histories[st.session_state.room] = []
                    st.rerun()
            with col2:
                if st.button("🚪 Logout", help="Sign out", use_container_width=True):
                    # Clear from session state
                    st.session_state.logged_in = False
                    st.session_state.username = None
                    st.session_state.session_token = None
                    # Clear from URL params
                    st.query_params.clear()
                    st.rerun()
            
            # Help Section
            st.markdown("""
            <div style='margin-top: 3rem; padding: 1.5rem; background: linear-gradient(135deg, rgba(26, 115, 232, 0.15) 0%, rgba(138, 180, 248, 0.1) 100%); border-radius: 12px; border: 1px solid rgba(26, 115, 232, 0.2);'>
                <h4 style='color: #aecbfa; margin: 0 0 1rem 0; font-size: 0.95rem; font-weight: 600; display: flex; align-items: center;'>
                    <span style='margin-right: 0.5rem;'>💡</span> Pro Tips
                </h4>
                <div style='color: #e3e3e3; font-size: 0.8rem; line-height: 1.6;'>
                    <p style='margin: 0 0 0.5rem 0;'>• <strong>Be specific</strong> — Ask detailed questions for better answers</p>
                    <p style='margin: 0 0 0.5rem 0;'>• <strong>Use rooms</strong> — Organize documents by topic</p>
                    <p style='margin: 0 0 0.5rem 0;'>• <strong>Check sources</strong> — Verify answers with references</p>
                    <p style='margin: 0;'>• <strong>Upload more</strong> — More docs = smarter answers</p>
                </div>
            </div>
            
            <div style='margin-top: 1.5rem; text-align: center; padding: 1rem; border-top: 1px solid rgba(255,255,255,0.1);'>
                <p style='color: #64748b; font-size: 0.7rem; margin: 0;'>Knowledge Hub v1.0</p>
                <p style='color: #475569; font-size: 0.65rem; margin: 0.25rem 0 0 0;'>Powered by Gemini AI</p>
            </div>
            """, unsafe_allow_html=True)

    # Main content
    # Only check/load vector store and QA system, do not ingest
    if not load_qa_system():
        st.error("Failed to load the QA system. Check your configuration and logs.")
        st.stop()
    # Main chat area with modern styling
    st.markdown("""
    <div class='chat-container'>
        <h3 style='margin-top: 0; color: #a5b4fc; font-weight: 700;'>💬 Chat with your Knowledge Base</h3>
        <p style='margin-bottom: 0; color: #94a3b8; font-weight: 500;'>Ask questions about your documents in <strong style='color: #a5b4fc;'>{}</strong></p>
    </div>
    """.format(st.session_state.room), unsafe_allow_html=True)
    
    # Show welcome message if no chat history
    if not st.session_state.chat_history:
        st.markdown("""
            <div style='text-align: center; padding: 3rem 2rem; background: linear-gradient(145deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.05) 100%); border-radius: 20px; border: 1px dashed rgba(99, 102, 241, 0.3); margin: 1rem 0;'>
                <div style='font-size: 4rem; margin-bottom: 1rem;'>🚀</div>
                <h3 style='color: #a5b4fc; margin: 0 0 0.5rem 0; font-weight: 700;'>Ready to explore your knowledge!</h3>
                <p style='color: #94a3b8; margin: 0 0 1.5rem 0; font-size: 1rem;'>Upload a document or ask a question to get started.</p>
                <div style='display: flex; justify-content: center; gap: 0.75rem; flex-wrap: wrap;'>
                    <span style='background: rgba(99, 102, 241, 0.15); color: #a5b4fc; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.85rem; cursor: pointer;'>💡 "Summarize my document"</span>
                    <span style='background: rgba(99, 102, 241, 0.15); color: #a5b4fc; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.85rem; cursor: pointer;'>🔍 "What are the key points?"</span>
                    <span style='background: rgba(99, 102, 241, 0.15); color: #a5b4fc; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.85rem; cursor: pointer;'>📊 "Compare the topics"</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        for chat in st.session_state.chat_history:
            with st.chat_message("user"):
                st.write(chat["question"])
            with st.chat_message("assistant"):
                st.write(chat["answer"])
                if show_sources and "sources" in chat:
                    with st.expander("📚 View Sources"):
                        for i, source in enumerate(chat["sources"], 1):
                            st.markdown(f"**Source {i}:** {source['metadata'].get('source', 'Unknown')}")
                            st.text(source["content"][:300] + "...")
                            st.markdown("---")
        question = st.chat_input("💬 Ask me anything about your documents...")
        if question:
            with st.chat_message("user"):
                st.write(question)
            with st.chat_message("assistant"):
                with st.spinner("🤔 Analyzing your documents..."):
                    try:
                        result = st.session_state.qa_chain.ask(
                            question,
                            chat_history=st.session_state.chat_history
                        )
                        st.write(result["answer"])
                        if show_sources and "sources" in result:
                            with st.expander("📚 View Sources"):
                                for i, source in enumerate(result["sources"], 1):
                                    st.markdown(f"**Source {i}:** {source['metadata'].get('source', 'Unknown')}")
                                    st.text(source["content"][:300] + "...")
                                    st.markdown("---")
                        st.session_state.chat_history.append(result)
                        st.session_state.chat_histories[st.session_state.room] = st.session_state.chat_history
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        # Footer
        st.markdown("""
        <div style='text-align: center; padding: 2rem 1rem; margin-top: 3rem; border-top: 1px solid rgba(255,255,255,0.1);'>
            <p style='color: #64748b; font-size: 0.85rem; margin: 0;'>
                <strong style='color: #a5b4fc;'>Knowledge Hub</strong> — AI-Powered RAG System
            </p>
            <p style='color: #475569; font-size: 0.75rem; margin: 0.5rem 0 0 0;'>
                Built with Streamlit • Gemini AI • ChromaDB • LangChain
            </p>
            <p style='color: #475569; font-size: 0.7rem; margin: 0.3rem 0 0 0;'>
                © 2026 • Made with ❤️
            </p>
        </div>
        """, unsafe_allow_html=True)

# Main entry point
if __name__ == "__main__":
    try:
        Config.validate()
        main()
    except ValueError as e:
        st.markdown("""
        <div style='text-align: center; padding: 3rem 2rem; margin: 2rem auto; max-width: 500px; background: linear-gradient(145deg, rgba(239, 68, 68, 0.1) 0%, rgba(220, 38, 38, 0.05) 100%); border-radius: 20px; border: 1px solid rgba(239, 68, 68, 0.3);'>
            <div style='font-size: 4rem; margin-bottom: 1rem;'>⚙️</div>
            <h2 style='color: #fca5a5; margin: 0 0 1rem 0;'>Configuration Required</h2>
            <p style='color: #94a3b8; margin: 0 0 1.5rem 0;'>Please set up your environment to get started.</p>
            <div style='text-align: left; background: rgba(0,0,0,0.2); padding: 1rem; border-radius: 12px; font-size: 0.9rem; color: #e2e8f0;'>
                <p style='margin: 0 0 0.5rem 0;'>1️⃣ Copy <code>.env.example</code> to <code>.env</code></p>
                <p style='margin: 0 0 0.5rem 0;'>2️⃣ Add your API key (Gemini/OpenAI)</p>
                <p style='margin: 0;'>3️⃣ Restart the application</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        st.markdown("""
        <div style='text-align: center; padding: 2rem; margin: 2rem auto; max-width: 500px; background: rgba(239, 68, 68, 0.1); border-radius: 16px; border: 1px solid rgba(239, 68, 68, 0.3);'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>❌</div>
            <h3 style='color: #fca5a5; margin: 0 0 0.5rem 0;'>Oops! Something went wrong</h3>
            <p style='color: #94a3b8; font-size: 0.9rem;'>{}</p>
        </div>
        """.format(str(e)), unsafe_allow_html=True)
