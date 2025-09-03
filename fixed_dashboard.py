import streamlit as st
import subprocess
import os
import sys
import time

# Page config
st.set_page_config(
    page_title="FinBuddy Fixed Dashboard",
    page_icon="💼",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .tool-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border-left: 5px solid var(--accent-color);
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>💼 FinBuddy Complete Dashboard</h1>
    <p>All 12 Tools with Proper GUI Launch</p>
</div>
""", unsafe_allow_html=True)

# Complete tool list - All 12 tools
TOOLS = [
    {
        "name": "IPO Manager",
        "folder": "##ipo_manager_all",
        "file": "app.py",
        "icon": "📊",
        "color": "#3498db"
    },
    {
        "name": "Money Manager",
        "folder": "#money_manager",
        "file": "app.py",
        "icon": "💰",
        "color": "#27ae60"
    },
    {
        "name": "WhatsApp Automation",
        "folder": "aut_whtspp_msg",
        "file": "whatsapp_invoice_sender.py", 
        "icon": "💬",
        "color": "#25d366"
    },
    {
        "name": "Email Automation",
        "folder": "auto_mail_sending",
        "file": "bulk_mailer.py",
        "icon": "📧", 
        "color": "#f39c12"
    },
    {
        "name": "Form Filler Extension",
        "folder": "auto-form-filler-extension/AutoFiller_Exctension/GUI",
        "file": "excel_to_json_gui.py",
        "icon": "📝",
        "color": "#9b59b6"
    },
    {
        "name": "Excel Merger",
        "folder": "excel-merger",
        "file": "merge_excels.py",
        "icon": "🔗",
        "color": "#1abc9c"
    },
    {
        "name": "GST Invoice Scanner",
        "folder": "GST-NO-SCANNER", 
        "file": "# dashboard.py",
        "icon": "🧾",
        "color": "#e74c3c"
    },
    {
        "name": "IPO Details Fetcher",
        "folder": "IPO Details fetch from SS/# SS-to-excel/_IPO_DASHBOARD",
        "file": "# ipo_dashboard.py",
        "icon": "📈",
        "color": "#fd79a8"
    },
    {
        "name": "GST Reconciliation",
        "folder": "reco",
        "file": "complete_dashboard.py",
        "icon": "📋",
        "color": "#00b894"
    },
    {
        "name": "Screenshot Cropper",
        "folder": "SS_cropper",
        "file": "gui_cropper.py",
        "icon": "✂️",
        "color": "#6c5ce7"
    },
    {
        "name": "Simple Invoice Generator",
        "folder": "GST-NO-SCANNER",
        "file": "simple_invoice_generator.py",
        "icon": "📄",
        "color": "#e67e22"
    },
    {
        "name": "Simple OCR Extractor",
        "folder": "GST-NO-SCANNER",
        "file": "simple_ocr_extractor.py",
        "icon": "🔍",
        "color": "#8e44ad"
    }
]

def launch_tool_fixed(tool):
    """Fixed tool launching with multiple methods"""
    
    tool_path = os.path.join(os.path.dirname(__file__), tool["folder"], tool["file"])
    tool_dir = os.path.dirname(tool_path)
    
    if not os.path.exists(tool_path):
        st.error(f"❌ Tool not found: {tool_path}")
        return False
    
    try:
        # Special handling for GST Reconciliation (Streamlit app)
        if tool["name"] == "GST Reconciliation":
            cmd = f'start "GST Reconciliation" /D "{tool_dir}" streamlit run "{tool["file"]}"'
            os.system(cmd)
            st.success(f"✅ {tool['name']} launched with Streamlit!")
            st.info("🌐 GST Reconciliation will open in browser at http://localhost:8502")
            return True
        
        # Method 1: Use start command (Windows specific) for other tools
        elif os.name == 'nt':  # Windows
            cmd = f'start "FinBuddy Tool" /D "{tool_dir}" python "{tool["file"]}"'
            os.system(cmd)
            st.success(f"✅ {tool['name']} launched with start command!")
            return True
        else:
            # Method 2: Subprocess with detach
            process = subprocess.Popen(
                [sys.executable, tool_path],
                cwd=tool_dir,
                creationflags=subprocess.CREATE_NEW_CONSOLE | subprocess.DETACHED_PROCESS,
                shell=False
            )
            st.success(f"✅ {tool['name']} launched! PID: {process.pid}")
            return True
            
    except Exception as e:
        st.error(f"❌ Failed to launch {tool['name']}: {str(e)}")
        return False

# Session state
if 'launched_tools' not in st.session_state:
    st.session_state.launched_tools = []

# Tool grid - 3 columns for better layout
col1, col2, col3 = st.columns(3)

for i, tool in enumerate(TOOLS):
    current_col = col1 if i % 3 == 0 else col2 if i % 3 == 1 else col3
    
    with current_col:
        st.markdown(f"""
        <div class="tool-card" style="--accent-color: {tool['color']}">
            <h3>{tool['icon']} {tool['name']}</h3>
            <p style="color: #666;">📁 {tool['folder']}</p>
            <p style="color: #666;">📄 {tool['file']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Launch button
        if st.button(f"🚀 Launch {tool['name']}", key=f"btn_{i}"):
            if launch_tool_fixed(tool):
                st.session_state.launched_tools.append(tool['name'])
                time.sleep(1)
                st.rerun()
        
        # Manual command
        st.code(f'cd "{tool["folder"]}" && python "{tool["file"]}"', language="bash")
        
        st.markdown("---")

# Debug section
st.markdown("## 🔧 Debug Information")

col_debug1, col_debug2, col_debug3 = st.columns(3)

with col_debug1:
    if st.button("🧪 Test Excel Merger"):
        tool_path = os.path.join(os.path.dirname(__file__), "excel-merger", "merge_excels.py")
        if os.path.exists(tool_path):
            st.info("File exists! Launching...")
            os.system(f'start "Excel Merger" /D "excel-merger" python "merge_excels.py"')
            st.success("Launched with os.system!")
        else:
            st.error("File not found!")

with col_debug2:
    if st.button("📝 Test Form Filler"):
        tool_path = os.path.join(os.path.dirname(__file__), "auto-form-filler-extension/AutoFiller_Exctension/GUI", "excel_to_json_gui.py")
        if os.path.exists(tool_path):
            st.info("File exists! Launching...")
            os.system(f'start "Form Filler" /D "auto-form-filler-extension/AutoFiller_Exctension/GUI" python "excel_to_json_gui.py"')
            st.success("Launched Form Filler!")
        else:
            st.error(f"File not found: {tool_path}")

with col_debug3:
    if st.button("📋 Test GST Reco"):
        tool_path = os.path.join(os.path.dirname(__file__), "reco", "complete_dashboard.py")
        if os.path.exists(tool_path):
            st.info("File exists! Launching with Streamlit...")
            os.system(f'start "GST Reco" /D "reco" streamlit run "complete_dashboard.py"')
            st.success("Launched GST Reconciliation with Streamlit!")
            st.info("🌐 Will open at http://localhost:8502")
        else:
            st.error(f"File not found: {tool_path}")

# Show launched tools
if st.session_state.launched_tools:
    st.markdown("### 🚀 Launched Tools:")
    for tool in st.session_state.launched_tools:
        st.markdown(f"✅ {tool}")

# Instructions
st.markdown("""
### 📋 Troubleshooting:

**If tools don't show GUI:**
1. Check Windows taskbar for new windows
2. Try manual commands shown above each tool
3. Some tools may take 5-10 seconds to load
4. Check if Python/dependencies are installed

**Manual Launch Examples:**
```bash
# Excel Merger
cd excel-merger
python merge_excels.py

# Form Filler
cd "auto-form-filler-extension/AutoFiller_Exctension/GUI"
python excel_to_json_gui.py

# GST Reconciliation (Streamlit app)
cd reco
streamlit run complete_dashboard.py
```
""")