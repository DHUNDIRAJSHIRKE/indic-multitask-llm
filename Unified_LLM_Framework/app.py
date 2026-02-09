# import json
# import gradio as gr
# from main import analyze, extract_text_from_file


# def run_analysis(text: str = None, file_path: str = None):
#     """Analyze text, URL, or uploaded file"""
#     # Determine input source
#     if file_path:
#         # Extract text from uploaded file
#         extracted = extract_text_from_file(file_path)
#         if extracted.startswith("Error:"):
#             return json.dumps({"error": extracted}, indent=2, ensure_ascii=False)
#         input_data = extracted
#     elif text and text.strip():
#         input_data = text
#     else:
#         return json.dumps({"error": "Please enter text, provide a URL, or upload a file."}, indent=2, ensure_ascii=False)

#     try:
#         result = analyze(input_data)
#         return json.dumps(result, indent=2, ensure_ascii=False)
#     except Exception as e:
#         return json.dumps({"error": str(e)}, indent=2, ensure_ascii=False)


# # Create Gradio interface
# with gr.Blocks(title="Multilingual Intelligence Analyzer") as demo:
#     gr.Markdown("# Indian Multilingual Intelligence Analyzer")
#     gr.Markdown("Analyze text in any Indic language or English. Supports NER, translation, sentiment analysis, and more.")
#     gr.Markdown("**Supports:** Direct text input, URLs, and file upload (JPG, PNG, PDF, DOCX, TXT)")
    
#     with gr.Row():
#         with gr.Column():
#             gr.Markdown("## Input Options")
            
#             input_text = gr.Textbox(
#                 label="📝 Text / URL Input",
#                 placeholder="Paste text or URL (e.g., https://example.com/article)",
#                 lines=8
#             )
            
#             gr.Markdown("### OR")
            
#             file_upload = gr.File(
#                 label="📄 Upload File",
#                 type="filepath",
#                 file_count="single",
#                 file_types=["image", ".pdf", ".docx", ".txt"]
#             )
            
#             gr.Markdown("**Supported formats:**\n- Images: JPG, PNG, BMP, TIFF\n- Documents: PDF, DOCX, TXT")
            
#             analyze_btn = gr.Button("🔍 Analyze", variant="primary", size="lg")
        
#         with gr.Column():
#             output = gr.Code(
#                 label="📊 Analysis Output (JSON)",
#                 language="json",
#                 lines=35
#             )
    
#     gr.Markdown("---")
#     gr.Markdown("### Example Inputs:")
#     gr.Examples(
#         examples=[
#             ["OMG!! 😱 @Apple_India புது #iPhone16Pro ஆர்டர் பண்ணிட்டேன்!!! $499 சும்மா கிடையாது bro", None],
#             ["नमस्ते! मैं @Microsoft_India से नया Surface Pro खरीदना चाहता हूं। लेकिन @Amazon_IN पर स्टॉक नहीं है।", None],
#             ["Hello! I want to buy iPhone 15 Pro from Apple India. But Amazon India is out of stock.", None],
#         ],
#         inputs=[input_text, file_upload],
#         outputs=output,
#         fn=run_analysis,
#         cache_examples=False,
#     )
    
#     analyze_btn.click(
#         run_analysis,
#         inputs=[input_text, file_upload],
#         outputs=output
#     )


# if __name__ == "__main__":
#     demo.launch()

# import json
# import gradio as gr
# from main import analyze, extract_text_from_file, get_ollama_models, update_llm # <--- Updated imports

# def run_analysis(text: str = None, file_path: str = None):
#     """Analyze text, URL, or uploaded file"""
#     # ... (Same logic as before) ...
#     if file_path:
#         extracted = extract_text_from_file(file_path)
#         if extracted.startswith("Error:"):
#             return json.dumps({"error": extracted}, indent=2, ensure_ascii=False)
#         input_data = extracted
#     elif text and text.strip():
#         input_data = text
#     else:
#         return json.dumps({"error": "Please enter text, provide a URL, or upload a file."}, indent=2, ensure_ascii=False)

#     try:
#         result = analyze(input_data)
#         return json.dumps(result, indent=2, ensure_ascii=False)
#     except Exception as e:
#         return json.dumps({"error": str(e)}, indent=2, ensure_ascii=False)

# def change_model(model_name):
#     """Callback to change the model"""
#     success = update_llm(model_name)
#     if success:
#         return gr.Info(f"Successfully switched to {model_name}")
#     else:
#         return gr.Error(f"Failed to switch to {model_name}")

# # Create Gradio interface
# with gr.Blocks(title="Multilingual Intelligence Analyzer") as demo:
#     gr.Markdown("# Indian Multilingual Intelligence Analyzer")
#     gr.Markdown("Analyze text in any Indic language or English. Supports NER, translation, sentiment analysis, and more.")
    
#     # --- NEW: Model Selection Row ---
#     with gr.Row():
#         available_models = get_ollama_models()
#         model_dropdown = gr.Dropdown(
#             choices=available_models,
#             value=available_models[0] if available_models else "qwen2.5:7b",
#             label="🤖 Select AI Model",
#             interactive=True
#         )
#         refresh_btn = gr.Button("🔄", scale=0, min_width=50, variant="secondary")
#     # --------------------------------

#     with gr.Row():
#         with gr.Column():
#             gr.Markdown("## Input Options")
#             input_text = gr.Textbox(
#                 label="📝 Text / URL Input",
#                 placeholder="Paste text or URL...",
#                 lines=8
#             )
#             gr.Markdown("### OR")
#             file_upload = gr.File(
#                 label="📄 Upload File",
#                 type="filepath",
#                 file_count="single",
#                 file_types=["image", ".pdf", ".docx", ".txt"]
#             )
#             analyze_btn = gr.Button("🔍 Analyze", variant="primary", size="lg")
        
#         with gr.Column():
#             output = gr.Code(
#                 label="📊 Analysis Output (JSON)",
#                 language="json",
#                 lines=35
#             )

#     # Event listeners
#     model_dropdown.change(fn=change_model, inputs=model_dropdown, outputs=None)
    
#     # Allow refreshing the model list without restarting app
#     def refresh_models():
#         models = get_ollama_models()
#         return gr.Dropdown(choices=models, value=models[0] if models else "")
        
#     refresh_btn.click(fn=refresh_models, inputs=None, outputs=model_dropdown)

#     analyze_btn.click(
#         run_analysis,
#         inputs=[input_text, file_upload],
#         outputs=output
#     )

# if __name__ == "__main__":
#     demo.launch()

# Version 3
# import json
# import gradio as gr
# from main import analyze, extract_text_from_file, get_ollama_models, update_llm, warmup_model

# # ==============================================================================
# # 1. SETUP & STARTUP
# # ==============================================================================

# # Run the warmup immediately when script starts
# print("--- STARTING SYSTEM ---")
# warmup_model()

# # ==============================================================================
# # 2. UI LOGIC
# # ==============================================================================

# def run_analysis(text_input, file_input):
#     """Router for analysis logic"""
#     if file_input:
#         extracted = extract_text_from_file(file_input)
#         if extracted.startswith("Error:"):
#             return json.dumps({"error": extracted}, indent=2)
#         input_data = extracted
#     elif text_input and text_input.strip():
#         input_data = text_input
#     else:
#         return json.dumps({"error": "No input provided."}, indent=2)

#     try:
#         # The heavy lifting
#         result = analyze(input_data)
#         return json.dumps(result, indent=2, ensure_ascii=False)
#     except Exception as e:
#         return json.dumps({"error": str(e)}, indent=2)

# def change_model_handler(model_name):
#     success = update_llm(model_name)
#     if success:
#         return gr.Info(f"Switched to {model_name}")
#     else:
#         return gr.Error("Failed to switch model")

# # ==============================================================================
# # 3. STYLING (MINIMALIST THEME)
# # ==============================================================================

# # Custom CSS to hide footer and clean up borders
# custom_css = """
# footer {visibility: hidden}
# .gradio-container {min-height: 0px !important;}
# h1 {text-align: center; font-family: 'Helvetica Neue', sans-serif; font-weight: 300; margin-bottom: 10px;}
# .contain {display: flex; flex-direction: column;}
# #component-0 {padding-top: 20px;} 
# """

# # Use a Soft theme for a modern, clean look
# theme = gr.themes.Soft(
#     primary_hue="orange",     # Subtle Indian context color
#     neutral_hue="slate",      # Clean greys
#     radius_size="sm",         # Small rounded corners for professionalism
#     text_size="md"
# ).set(
#     body_background_fill="#0f1117",  # Dark mode background
#     block_background_fill="#1a1c24", # Slightly lighter blocks
#     block_border_width="0px",        # Minimalist no-border look
#     button_primary_background_fill="#e85d04", # Vibrant orange button
# )

# # ==============================================================================
# # 4. INTERFACE LAYOUT
# # ==============================================================================

# # Note: In Gradio 6.0+, theme and css are passed to launch(), not Blocks()
# with gr.Blocks(title="Intel Analyzer") as demo:
    
#     # --- HEADER ---
#     gr.Markdown("# 🇮🇳 Intelligence Analyzer")
    
#     # --- TOP CONTROL BAR (Compact) ---
#     with gr.Row(variant="panel"):
#         with gr.Column(scale=4):
#              model_dropdown = gr.Dropdown(
#                 choices=get_ollama_models(),
#                 value="qwen2.5:7b",
#                 label="Active Model",
#                 interactive=True,
#                 container=False # Removes the box around it for minimalism
#             )
#         with gr.Column(scale=1, min_width=50):
#             refresh_btn = gr.Button("🔄", size="sm", variant="secondary")

#     # --- MAIN CONTENT ---
#     with gr.Row():
        
#         # LEFT COLUMN: INPUTS
#         with gr.Column(scale=1):
#             with gr.Tabs():
#                 with gr.TabItem("📝 Text Input"):
#                     input_text = gr.Textbox(
#                         label="", # Hidden label for minimalism
#                         placeholder="Paste intelligence data, social media posts, or URLs here...",
#                         lines=12
#                     )
                
#                 with gr.TabItem("📂 File Upload"):
#                     file_upload = gr.File(
#                         label="Upload Document or Image",
#                         type="filepath",
#                         file_count="single",
#                         file_types=["image", ".pdf", ".docx", ".txt"],
#                         height=200
#                     )

#             analyze_btn = gr.Button("🚀 ANALYZE DATA", variant="primary", size="lg")

#         # RIGHT COLUMN: OUTPUT
#         with gr.Column(scale=1):
#             output_json = gr.Code(
#                 label="Intelligence Output",
#                 language="json",
#                 lines=14,
#                 interactive=False
#             )

#     # --- EVENT WIRING ---
    
#     # Analysis Trigger
#     analyze_btn.click(
#         fn=run_analysis,
#         inputs=[input_text, file_upload],
#         outputs=output_json
#     )
    
#     # Model Switching
#     model_dropdown.change(fn=change_model_handler, inputs=model_dropdown, outputs=None)
    
#     # Refresh Models List
#     def refresh_models():
#         models = get_ollama_models()
#         return gr.Dropdown(choices=models)
        
#     refresh_btn.click(fn=refresh_models, inputs=None, outputs=model_dropdown)

# if __name__ == "__main__":
#     # Fix: Theme and CSS are now passed here in Gradio 6.0+
    # demo.launch(theme=theme, css=custom_css)
import json
import gradio as gr
from main import analyze, extract_text_from_file, get_ollama_models, update_llm, warmup_model

# ==============================================================================
# STARTUP
# ==============================================================================
print("--- STARTING SYSTEM ---")
warmup_model()

# ==============================================================================
# CORE FUNCTIONS
# ==============================================================================

def run_analysis(text_input, file_input):
    """Router for analysis logic"""
    if file_input:
        extracted = extract_text_from_file(file_input)
        if extracted.startswith("Error:"):
            return json.dumps({"error": extracted}, indent=2)
        input_data = extracted
    elif text_input and text_input.strip():
        input_data = text_input
    else:
        return json.dumps({"error": "No input provided."}, indent=2)

    try:
        result = analyze(input_data)
        return json.dumps(result, indent=2, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)

def change_model_handler(model_name):
    success = update_llm(model_name)
    if success:
        return gr.Info(f"✓ Switched to {model_name}")
    else:
        return gr.Error("Failed to switch model")

def refresh_models():
    models = get_ollama_models()
    return gr.Dropdown(choices=models, value=models[0] if models else "qwen2.5:7b")

# ==============================================================================
# GLASSMORPHISM STYLING
# ==============================================================================

custom_css = """
/* Import modern font */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

/* Global Reset & Base */
* {
    font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif !important;
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%) !important;
    background-attachment: fixed !important;
    min-height: 100vh;
}

/* Hide Gradio footer */
footer {
    display: none !important;
}

/* Main Container */
.gradio-container {
    max-width: 1400px !important;
    margin: 0 auto !important;
    padding: 2rem 1.5rem !important;
}

/* Animated Background Blobs */
body::before,
body::after {
    content: '';
    position: fixed;
    border-radius: 50%;
    filter: blur(80px);
    opacity: 0.6;
    z-index: 0;
    animation: float 20s ease-in-out infinite;
}

body::before {
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, #667eea 0%, transparent 70%);
    top: -200px;
    right: -200px;
    animation-delay: -5s;
}

body::after {
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, #764ba2 0%, transparent 70%);
    bottom: -150px;
    left: -150px;
}

@keyframes float {
    0%, 100% { transform: translate(0, 0) scale(1); }
    33% { transform: translate(100px, -100px) scale(1.1); }
    66% { transform: translate(-50px, 100px) scale(0.9); }
}

/* Glass Card Base */
.glass-card {
    background: rgba(255, 255, 255, 0.25) !important;
    backdrop-filter: blur(12px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(12px) saturate(180%) !important;
    border-radius: 24px !important;
    border: 1.5px solid rgba(255, 255, 255, 0.4) !important;
    box-shadow: 
        0 8px 32px rgba(31, 38, 135, 0.15),
        inset 0 1px 0 rgba(255, 255, 255, 0.6) !important;
    padding: 2rem !important;
    position: relative;
    z-index: 1;
    transition: all 0.3s ease !important;
}

.glass-card:hover {
    transform: translateY(-4px) !important;
    box-shadow: 
        0 12px 40px rgba(31, 38, 135, 0.2),
        inset 0 1px 0 rgba(255, 255, 255, 0.6) !important;
}

/* Header Glass */
.header-glass {
    background: rgba(255, 255, 255, 0.35) !important;
    backdrop-filter: blur(16px) saturate(200%) !important;
    -webkit-backdrop-filter: blur(16px) saturate(200%) !important;
    border-radius: 28px !important;
    border: 2px solid rgba(255, 255, 255, 0.5) !important;
    padding: 3rem 2.5rem !important;
    margin-bottom: 2.5rem !important;
    text-align: center;
    box-shadow: 
        0 12px 48px rgba(102, 126, 234, 0.25),
        inset 0 2px 0 rgba(255, 255, 255, 0.7) !important;
    position: relative;
    z-index: 1;
}

.header-glass h1 {
    background: linear-gradient(135deg, #5a67d8 0%, #764ba2 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    font-size: 3rem !important;
    font-weight: 700 !important;
    margin-bottom: 0.5rem !important;
    letter-spacing: -0.03em;
}

.header-glass p {
    color: #4a5568 !important;
    font-size: 1.2rem !important;
    font-weight: 400 !important;
    opacity: 0.9;
}

/* Control Panel Glass */
.control-glass {
    background: rgba(255, 255, 255, 0.3) !important;
    backdrop-filter: blur(10px) !important;
    -webkit-backdrop-filter: blur(10px) !important;
    border-radius: 20px !important;
    border: 1.5px solid rgba(255, 255, 255, 0.45) !important;
    padding: 1.5rem !important;
    margin-bottom: 2rem !important;
    box-shadow: 0 6px 24px rgba(90, 103, 216, 0.15) !important;
}

/* Dropdown Styling */
.dropdown-glass select,
.dropdown-glass input {
    background: rgba(255, 255, 255, 0.5) !important;
    backdrop-filter: blur(8px) !important;
    border: 1.5px solid rgba(90, 103, 216, 0.3) !important;
    border-radius: 14px !important;
    padding: 0.9rem 1.2rem !important;
    color: #2d3748 !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05) !important;
}

.dropdown-glass select:hover,
.dropdown-glass input:hover {
    background: rgba(255, 255, 255, 0.65) !important;
    border-color: #5a67d8 !important;
    box-shadow: 0 4px 16px rgba(90, 103, 216, 0.2) !important;
}

.dropdown-glass select:focus,
.dropdown-glass input:focus {
    background: rgba(255, 255, 255, 0.7) !important;
    border-color: #5a67d8 !important;
    outline: none !important;
    box-shadow: 0 4px 20px rgba(90, 103, 216, 0.3) !important;
}

/* Label Styling */
label {
    color: #2d3748 !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    margin-bottom: 0.5rem !important;
    display: block;
}

/* Tab Styling */
.tab-nav {
    background: rgba(255, 255, 255, 0.2) !important;
    backdrop-filter: blur(8px) !important;
    border-radius: 16px !important;
    padding: 0.4rem !important;
    margin-bottom: 1rem !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
}

.tab-nav button {
    background: transparent !important;
    color: #4a5568 !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.3s ease !important;
}

.tab-nav button:hover {
    background: rgba(255, 255, 255, 0.3) !important;
    color: #2d3748 !important;
}

.tab-nav button.selected {
    background: rgba(255, 255, 255, 0.6) !important;
    backdrop-filter: blur(12px) !important;
    color: #5a67d8 !important;
    box-shadow: 0 4px 12px rgba(90, 103, 216, 0.2) !important;
}

/* Input Fields */
textarea {
    background: rgba(255, 255, 255, 0.5) !important;
    backdrop-filter: blur(8px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.4) !important;
    border-radius: 16px !important;
    padding: 1.2rem !important;
    color: #2d3748 !important;
    font-size: 0.95rem !important;
    transition: all 0.3s ease !important;
    resize: vertical !important;
    min-height: 200px !important;
}

textarea:focus {
    background: rgba(255, 255, 255, 0.65) !important;
    border-color: #5a67d8 !important;
    outline: none !important;
    box-shadow: 0 6px 24px rgba(90, 103, 216, 0.2) !important;
}

textarea::placeholder {
    color: #718096 !important;
    opacity: 0.7;
}

/* File Upload Area */
.file-upload-area {
    background: rgba(255, 255, 255, 0.4) !important;
    backdrop-filter: blur(8px) !important;
    border: 2px dashed rgba(90, 103, 216, 0.4) !important;
    border-radius: 16px !important;
    padding: 2rem !important;
    text-align: center;
    transition: all 0.3s ease !important;
    cursor: pointer;
}

.file-upload-area:hover {
    background: rgba(255, 255, 255, 0.5) !important;
    border-color: #5a67d8 !important;
    box-shadow: 0 4px 16px rgba(90, 103, 216, 0.15) !important;
}

/* Primary Button - Glass Style */
.glass-button {
    background: linear-gradient(135deg, rgba(90, 103, 216, 0.9) 0%, rgba(118, 75, 162, 0.9) 100%) !important;
    backdrop-filter: blur(12px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.4) !important;
    border-radius: 16px !important;
    padding: 1.1rem 2.5rem !important;
    color: white !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    cursor: pointer;
    transition: all 0.3s ease !important;
    box-shadow: 
        0 8px 24px rgba(90, 103, 216, 0.35),
        inset 0 1px 0 rgba(255, 255, 255, 0.3) !important;
    width: 100%;
    margin-top: 1.5rem !important;
}

.glass-button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 
        0 12px 36px rgba(90, 103, 216, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.3) !important;
    background: linear-gradient(135deg, rgba(90, 103, 216, 1) 0%, rgba(118, 75, 162, 1) 100%) !important;
}

.glass-button:active {
    transform: translateY(-1px) !important;
}

/* Secondary Button - Refresh */
.refresh-button {
    background: rgba(255, 255, 255, 0.5) !important;
    backdrop-filter: blur(8px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.5) !important;
    border-radius: 14px !important;
    padding: 0.9rem 1.2rem !important;
    color: #5a67d8 !important;
    font-size: 1.2rem !important;
    cursor: pointer;
    transition: all 0.3s ease !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05) !important;
}

.refresh-button:hover {
    background: rgba(255, 255, 255, 0.7) !important;
    border-color: #5a67d8 !important;
    transform: rotate(180deg) !important;
    box-shadow: 0 4px 12px rgba(90, 103, 216, 0.2) !important;
}

/* Output Code Area */
.output-glass {
    background: rgba(255, 255, 255, 0.4) !important;
    backdrop-filter: blur(10px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.4) !important;
    border-radius: 16px !important;
    padding: 0 !important;
    overflow: hidden;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08) !important;
}

.output-glass pre {
    background: rgba(255, 255, 255, 0.3) !important;
    backdrop-filter: blur(8px) !important;
    padding: 1.5rem !important;
    margin: 0 !important;
    border-radius: 16px !important;
    color: #2d3748 !important;
    font-size: 0.9rem !important;
    line-height: 1.6 !important;
    max-height: 500px !important;
    overflow-y: auto !important;
}

/* Section Headers */
.section-header {
    color: #2d3748 !important;
    font-size: 1.3rem !important;
    font-weight: 600 !important;
    margin-bottom: 1.2rem !important;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Info Box */
.info-box {
    background: rgba(90, 103, 216, 0.15) !important;
    backdrop-filter: blur(8px) !important;
    border-radius: 12px !important;
    padding: 1rem 1.2rem !important;
    margin-top: 1rem !important;
    border-left: 4px solid #5a67d8 !important;
    color: #2d3748 !important;
    font-size: 0.9rem !important;
}

.info-box strong {
    color: #5a67d8 !important;
    display: block;
    margin-bottom: 0.5rem;
}

/* Examples Accordion */
.accordion {
    background: rgba(255, 255, 255, 0.3) !important;
    backdrop-filter: blur(8px) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255, 255, 255, 0.4) !important;
    margin-top: 1.5rem !important;
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.3);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #5a67d8 0%, #764ba2 100%);
    border-radius: 10px;
    border: 2px solid rgba(255, 255, 255, 0.3);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, #4a57c8 0%, #664a92 100%);
}

/* Responsive Design */
@media (max-width: 1200px) {
    .gradio-container {
        padding: 1.5rem 1rem !important;
    }
    
    .header-glass {
        padding: 2.5rem 2rem !important;
    }
    
    .header-glass h1 {
        font-size: 2.5rem !important;
    }
}

@media (max-width: 768px) {
    .gradio-container {
        padding: 1rem 0.75rem !important;
    }
    
    .header-glass {
        padding: 2rem 1.5rem !important;
        margin-bottom: 1.5rem !important;
    }
    
    .header-glass h1 {
        font-size: 2rem !important;
    }
    
    .header-glass p {
        font-size: 1rem !important;
    }
    
    .glass-card {
        padding: 1.5rem !important;
    }
    
    .control-glass {
        padding: 1rem !important;
    }
    
    .glass-button {
        padding: 1rem 2rem !important;
        font-size: 1rem !important;
    }
}

@media (max-width: 480px) {
    .header-glass h1 {
        font-size: 1.6rem !important;
    }
    
    .header-glass p {
        font-size: 0.9rem !important;
    }
    
    .glass-card {
        padding: 1.25rem !important;
    }
}

/* Fade-in Animation */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.glass-card,
.header-glass,
.control-glass {
    animation: fadeInUp 0.6s ease-out;
}

/* Shimmer effect on hover */
@keyframes shimmer {
    0% { background-position: -1000px 0; }
    100% { background-position: 1000px 0; }
}

.glass-button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
    transition: left 0.5s;
}

.glass-button:hover::before {
    left: 100%;
}
"""

# Modern glassmorphism theme
theme = gr.themes.Soft(
    primary_hue="indigo",
    secondary_hue="purple",
    neutral_hue="slate",
    radius_size="lg",
    text_size="md",
    spacing_size="md"
)

# ==============================================================================
# INTERFACE
# ==============================================================================

with gr.Blocks(title="🇮🇳 Intelligence Analyzer", css=custom_css, theme=theme) as demo:
    
    # Header
    with gr.Row():
        with gr.Column(elem_classes="header-glass"):
            gr.HTML("""
                <h1>🇮🇳 Intelligence Analyzer</h1>
                <p>Advanced multilingual text analysis with AI-powered insights</p>
            """)
    
    # Control Panel
    with gr.Row(elem_classes="control-glass"):
        with gr.Column(scale=5, elem_classes="dropdown-glass"):
            model_dropdown = gr.Dropdown(
                choices=get_ollama_models(),
                value="qwen2.5:7b",
                label="🤖 AI Model",
                info="Select your analysis engine",
                interactive=True
            )
        with gr.Column(scale=1, min_width=70):
            refresh_btn = gr.Button("🔄", size="lg", elem_classes="refresh-button")
    
    # Main Content Area
    with gr.Row():
        
        # Left: Input Section
        with gr.Column(scale=1, elem_classes="glass-card"):
            gr.HTML('<div class="section-header">📥 Data Input</div>')
            
            with gr.Tabs():
                with gr.TabItem("📝 Text Input"):
                    input_text = gr.Textbox(
                        label="",
                        placeholder="🌐 Paste multilingual text, social media posts, or URLs here...\n\n✨ Supports: Hindi, Tamil, Telugu, and all major Indian languages",
                        lines=8,
                        max_lines=12
                    )
                
                with gr.TabItem("📁 File Upload"):
                    file_upload = gr.File(
                        label="Upload Document or Image",
                        type="filepath",
                        file_count="single",
                        file_types=["image", ".pdf", ".docx", ".txt"],
                        elem_classes="file-upload-area"
                    )
                    gr.HTML("""
                        <div class="info-box">
                            <strong>📎 Supported formats:</strong>
                            <ul style="margin: 0.5rem 0 0 1.2rem; padding: 0;">
                                <li>🖼️ Images: JPG, PNG, BMP, TIFF</li>
                                <li>📄 Documents: PDF, DOCX, TXT</li>
                            </ul>
                        </div>
                    """)
            
            analyze_btn = gr.Button(
                "🚀 ANALYZE DATA", 
                elem_classes="glass-button"
            )
            
            # Quick Examples
            with gr.Accordion("💡 Try Sample Inputs", open=False, elem_classes="accordion"):
                gr.Examples(
                    examples=[
                        ["OMG!! 😱 @Apple_India புது #iPhone16Pro ஆர்டர் பண்ணிட்டேன்!!! $499 சும்மா கிடையாது bro"],
                        ["नमस्ते! मैं @Microsoft_India से नया Surface Pro खरीदना चाहता हूं। लेकिन @Amazon_IN पर स्टॉक नहीं है।"],
                    ],
                    inputs=[input_text],
                    cache_examples=False,
                )
        
        # Right: Output Section
        with gr.Column(scale=1, elem_classes="glass-card"):
            gr.HTML('<div class="section-header">📊 Analysis Results</div>')
            
            output_json = gr.Code(
                label="",
                language="json",
                lines=16,
                interactive=False,
                elem_classes="output-glass"
            )
            
            gr.HTML("""
                <div class="info-box">
                    <strong>🎯 Output includes:</strong>
                    <ul style="margin: 0.5rem 0 0 1.2rem; padding: 0;">
                        <li>Named Entity Recognition (NER)</li>
                        <li>Sentiment Analysis</li>
                        <li>Language Detection</li>
                        <li>Translation & Insights</li>
                    </ul>
                </div>
            """)
    
    # Event Handlers
    analyze_btn.click(
        fn=run_analysis,
        inputs=[input_text, file_upload],
        outputs=output_json
    )
    
    model_dropdown.change(
        fn=change_model_handler,
        inputs=model_dropdown,
        outputs=None
    )
    
    refresh_btn.click(
        fn=refresh_models,
        inputs=None,
        outputs=model_dropdown
    )

if __name__ == "__main__":
    demo.launch(share=False)