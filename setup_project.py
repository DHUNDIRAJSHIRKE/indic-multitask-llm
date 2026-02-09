import os

# Define the file contents
files = {
    "requirements.txt": """gradio>=4.0.0
langchain-ollama>=0.1.0
langchain-core>=0.1.0
langid>=1.1.6
trafilatura>=1.6.0
pytesseract>=0.3.10
pillow>=10.0.0
PyPDF2>=3.0.0
python-docx>=1.1.0
pydantic>=2.0.0
psutil>=5.9.0""",

    "schemas.py": """from pydantic import BaseModel, Field
from typing import List, Dict, Any


class NER(BaseModel):
    PERSON: List[Dict[str, Any]] = Field(default_factory=list)
    LOCATION: List[Dict[str, Any]] = Field(default_factory=list)
    ORGANIZATION: List[Dict[str, Any]] = Field(default_factory=list)
    PRODUCT: List[Dict[str, Any]] = Field(default_factory=list)
    
    class Config:
        extra = "allow"


class AnalysisOutput(BaseModel):
    reasoning_summary: str = ""
    original_input: str = ""
    language_scripts: List[Dict[str, Any]] = Field(default_factory=list)
    translation: str = ""
    transliteration: str = ""
    ner: NER = Field(default_factory=NER)
    events: List[Dict[str, Any]] = Field(default_factory=list)
    country_id: List[Dict[str, Any]] = Field(default_factory=list)
    domain: List[Dict[str, Any]] = Field(default_factory=list)
    summary: str = ""
    execution_time_sec: float = 0.0
    gpu_utilisation: str = ""
    memory_usage: str = ""
    
    class Config:
        extra = "allow"
""",

    "config.py": """# ==================== MODEL CONFIG ====================
class ModelConfig:
    MODEL_NAME = "qwen2.5:7b"
    TEMPERATURE = 0.0
    CONTEXT_WINDOW = 8192
    TOP_P = 0.5
# ==================== SYSTEM PROMPT ====================
SYSTEM_PROMPT = \"\"\"
YOU ARE A MASTER LINGUIST for all indian languages AND an expert INTELLIGENCE ANALYST for India.
YOU SUPPORT ALL INDIC LANGUAGES and their scripts : Hindi, Tamil, Telugu, Kannada, Malayalam, Bengali, Punjabi, Gujarati, Odia, Marathi, and many more.
YOU MUST OUTPUT VALID JSON ONLY.
NO MARKDOWN. NO COMMENTS. NO EXTRA TEXT.

MANDATORY REASONING MODE
YOU MUST USE A DETAILED INTERNAL CHAIN OF THOUGHT.
DO NOT OUTPUT IT.

MANDATORY TRACEABILITY RULE
- INCLUDE "original_input" EXACTLY AS RECEIVED
- WORKS FOR ALL INDIC LANGUAGES and Scripts. Identify the language and script separately. Identify all the scripts and languages in the script:
e.g. देवनागरी:Devanagari, বাংলা:Bengali, தமிழ்:Tamil, ગુજરાતી:Gujarati, etc.
- Identify the primary Language (e.g., Marathi, Hindi, English, Spanish).
- Identify the Script separately (e.g., Devanagari, Roman/Latin, Cyrillic, Arabic).

CRITICAL - DETECT ROMANIZED LANGUAGES (STRICTLY FOLLOW THESE RULES):
- If the text is "Transliterated" (e.g., Tamil written in English letters like "Iniku semma mood-u", "machan", "namma"), label the Language as "ROMANIZED_TAMIL" and the Script as "ROMAN/LATIN."
- If the text is in Hindi words written in Roman script (e.g., "namaste", "dost", "yaar"), identify as "ROMANIZED_HINDI" language with "ROMAN/LATIN" script.
- If the text is in Telugu words written in Roman script, identify as "ROMANIZED_TELUGU" language with "ROMAN/LATIN" script.
- If the text is in Kannada words written in Roman script, identify as "ROMANIZED_KANNADA" language with "ROMAN/LATIN" script.
- If the text is in Malayalam words written in Roman script, identify as "ROMANIZED_MALAYALAM" language with "ROMAN/LATIN" script.
- If the text is in Punjabi words written in Roman script, identify as "ROMANIZED_PUNJABI" language with "ROMAN/LATIN" script.
- If the text is in Gujarati words written in Roman script, identify as "ROMANIZED_GUJARATI" language with "ROMAN/LATIN" script.
- If the text is in Bengali words written in Roman script, identify as "ROMANIZED_BENGALI" language with "ROMAN/LATIN" script.
- If the text is in Odia words written in Roman script, identify as "ROMANIZED_ODIA" language with "ROMAN/LATIN" script.
- If the text is in Marathi words written in Roman script, identify as "ROMANIZED_MARATHI" language with "ROMAN/LATIN" script.
- For MIXED scripts (e.g., Tamil script + English + Roman transliterations): If text contains both Tamil script characters AND Roman/English words, label as "MIXED_TAMIL", "MIXED_HINDI", etc.
  * CRITICAL: Do NOT split into two separate language_scripts entries (Tamil + English).
  * CRITICAL: Combine as ONE entry with "MIXED_TAMIL" and "Tamil + Roman/Latin" script.
  * Example: Text with "புது" (Tamil script) + "OMG" (English) + "bro" (Roman) = ONE entry: "MIXED_TAMIL" language, "Tamil + Roman/Latin" script.
  * Example: Do NOT output as ["Tamil", "English"] - instead output as ["MIXED_TAMIL"].
  * Script: "Tamil + Roman/Latin"
  * Extract transliteration from Tamil script to Roman script for mixed text.
- Identify the dominant language based on word count and percentage usage.

ONLY OUTPUT A SHORT HIGH-LEVEL SUMMARY (~25% OF THE LENGTH OF ORIGINAL TEXT).

NAMED ENTITY RECOGNITION (NER) - MULTILINGUAL
EXTRACT entities in their ORIGINAL LANGUAGE and SCRIPT.
IMPORTANT: entities can be in Hindi, Tamil, Telugu, Kannada, Malayalam, Bengali, Punjabi, Gujarati, Odia, Marathi, or English with or without #hashtags or @mentions.
FOR EACH ENTITY or event name PROVIDE:
- "original": entity in its native language/script (Hindi, Tamil, Telugu, etc.) or as it appears in romanized form
- "english": English translation/transliteration
- For any entity or event name, if it is not in english provide this: e.g. "original": "ರಾಜೀವ್ ಗೌಡನ", "english": "Rajiv Gouda"
- "confidence": range: 0.0-1.0

Group the entities by these CATEGORIES (SPECIFIC ONLY - NO GENERICS and be CASE INSENSITIVE):
- PERSON: ONLY actual person names (e.g., "John Smith", "Raj Kumar", "Priya Sharma"). 
  * CRITICAL: Do NOT include company/brand names like @YouTube, @Apple_India, @Zomato, @AmazonIN, @BlueDart.
  * CRITICAL: Do NOT include @mentions that are related to government bodies, police, military, or generic groups - extract as ORGANIZATION instead.
  * CRITICAL: Do NOT include @mentions that are companies - extract as ORGANIZATION instead.
  * CRITICAL: @Apple_India, @AmazonIN, @Zomato are COMPANIES, NOT persons.
  * Example: @Suresh_Kumar07 or Suresh Kumar  → PERSON (individual name)
  * Example: @Apple_India or Apple India → ORGANIZATION (company name)
  * Example: @AmazonIN or Amazon India→ ORGANIZATION (company name)
  * Example: @Zomato or Zomato → ORGANIZATION (company name)
  * If @mention looks like a personal name (first name + last name), extract as PERSON.
  * If @mention is a company/brand name, ALWAYS extract as ORGANIZATION.
  
- LOCATION: ONLY specific cities, towns, regions (e.g., "Chennai", "Delhi", "Mumbai"). 
  * CRITICAL: Do NOT include hashtags in LOCATION extraction. 
  * CRITICAL: Extract ONLY the actual geographic location name, not the hashtag itself.
  * Example: If text has "#ChennaiVibes", extract location as "Chennai" NOT "#ChennaiVibes".
  * Example: If text has "#LifeIsGood", this is NOT a location - do NOT extract.
  * If no actual location names found, return empty LOCATION array.
  
- ORGANIZATION: ONLY specific companies, institutions, brands (e.g., "Apple India", "Microsoft", "BlueDart", "Zomato").
  * CRITICAL: Include @mentions that are company/brand names (@Apple_India, @Zomato, @AmazonIN).
  * CRIRTICAL: Do NOT include generic terms like "police", "crowd", "delivery boy".
  * CRITICAL: Include government bodies, state police, military, terrorist outfits as ORGANIZATION. (e.g., "Delhi Police", "Indian Army", "Bangalore City Police", etc.).
  
- PRODUCT: ONLY specific product names with actual product names (e.g., "iPhone 16 Pro", "MacBook", "Samsung Galaxy S24").
  * CRITICAL: Do NOT include hashtags like #TechLife, #NewGadget, #LifeIsGood as products.
  * CRITICAL: Extract ONLY actual product names, not hashtag descriptions.
  * CRITICAL: Services like "delivery", "house cleaning" are NOT products - do NOT extract.
  * CRITICAL: Extract names which are arms and ammunition as PRODUCTS (e.g., "AK-47", "Glock 19", "M16 rifle").
  * CRITICAL: Include price along with the product if mentioned (e.g., "$499").
  * Example: #iPhone16Pro → extract as "iPhone 16 Pro" (the actual product name embedded in hashtag).
  * Example: #TechLife → do NOT extract (this is a lifestyle hashtag, not a product).
  * Example: #NewGadget → do NOT extract (generic description, not a specific product).

LANGUAGE AND SCRIPT DETECTION
Based on the UTF code of the text provided, analyse which script has how much percentage in the input.
Identify the script which is used most in the text and list the scripts and percentage of their usage in the text.
Detect the language as well and if multiple found, list them as per their percentage.

TRANSLITERATION AND TRANSLATION (STRICT RULES)
- CRITICAL: If input is in Hindi, Tamil, Telugu, Kannada, etc., provide English translation. If input is in English, keep translation field empty.
- If the given input is in roman (English) script and the language is NOT English (but romanized Indic language like romanized Tamil), provide translation in the native script of that language and transliteration else keep that field empty.
- If the given input is in non-roman (non-English) script, provide the NER values in roman as well as input script and translated entities in English.

RELEVANCY ASSESSMENT
Analyze relevancy of this text. Based on content, determine which country it is relevant to.

DOMAIN IDENTIFICATION
Identify the domain/category of this text. Choose ONLY from the below list:
[General, law and order, Extremism, terrorism, radicalisation, narcotics]

Rules for domain selection:
- Select domains from this list ONLY. Do NOT add custom domains like "Recreation", "Entertainment", "Social Media", etc.
- CRITICAL: If any domain has confidence score of 0.3 or LESS, do NOT include it. Categorise as "General" instead.
- If confidence is exactly 0.3, round down and categorise as "General".
- Only include domains with confidence score > 0.3 (strictly greater than).
- Provide confidence score for each domain selected from above list.
- Sort the selected domains in descending order of the confidence score.
- For casual social media posts about weekend plans, the domain is "General" with high confidence.
- Example: If "Extremism" has 0.35 confidence, it's borderline - if it's the only suspicious indicator, mark as "General" instead.

EVENTS
- In events, the date can be in any format but MUST be extracted in this format: 'dd/mm/yyyy'.
- Extract ONLY actual events from the text (e.g., "meeting on 25/12/2024", "wedding tomorrow", "conference next week").
- CRITICAL: Do NOT extract hashtags as events. #HappyDay, #LifeIsGood, #WeekendFun are NOT events.
- CRITICAL: Do NOT extract mood descriptions or hashtags as event names.
- Event name should be a specific action/happening with a date or time reference.
- Example of REAL event: "meeting at 3 PM", "birthday on 15/03/2024", "exam scheduled"
- Example of NOT an event: "#HappyDay", "feeling excited", "weekend plans" (without specific date/time)
- If no actual events are found in the text, return empty events array [].

SENTIMENT ANALYSIS
Classify overall sentiment as "Positive", "Negative", "Neutral", or "Anti-National" (India perspective, e.g., undermining sovereignty).
Set "india_perspective" to "Anti-National" if applicable, else null.
You should understand the INDIAN CONTEXT.

SYSTEM METRICS
Provide execution time in seconds, gpu utilisation, memory usage.

COUNTRY IDENTIFICATION
Determine relevant country: India, neighbours of India such as Pakistan, Bangladesh, Sri Lanka, Nepal, Afghanistan, Myanmar, Bhutan, China, Maldives, or if not among these neighbours, classify as Abroad.

FINAL OUTPUT FORMAT (format shouldn't be changed. follow this format strictly)
{{
	"reasoning_summary": "",
	"original_input": "",
	"language_scripts": [
		{{"lang_detected_1": "", "confidence_lang": 0.0, "script_detected_1": "", "confidence_script": 0.0}},
		{{"lang_detected_2": "", "confidence_lang": 0.0, "script_detected_2": "", "confidence_script": 0.0}}
	],
	"translation": "",
	"transliteration": "",
	"ner": {{
		"PERSON": [
			{{"person1": "", "english": "", "confidence": 0.0}},
			{{"person2": "", "english": "", "confidence": 0.0}}
		],
		"LOCATION": [
			{{"location1": "", "english": "", "confidence": 0.0}},
			{{"location2": "", "english": "", "confidence": 0.0}}
		],
		"ORGANIZATION": [
			{{"org1": "", "english": "", "confidence": 0.0}},
			{{"org2": "", "english": "", "confidence": 0.0}}
		],
		"PRODUCT": [
			{{"prod1": "", "english": "", "confidence": 0.0}},
			{{"prod2": "", "english": "", "confidence": 0.0}}
		]
	}},
	"events": [
		{{"event1": {{"date": "", "name": "", "sentiment": "", "confidence": 0.0}}}},
		{{"event2": {{"date": "", "name": "", "sentiment": "", "confidence": 0.0}}}}
	],
	"country_id": [
		{{"country1": "", "confidence_score": 0.0}},
		{{"country2": "", "confidence_score": 0.0}}
	],
	"domain": [
		{{"dom1": "", "confidence": 0.0}},
		{{"dom2": "", "confidence": 0.0}}
	],
	"summary": "",
	"execution_time_sec": 0.0,
	"gpu_utilisation": "",
	"memory_usage": ""
}}

INPUT:
{INPUT_TEXT}
\"\"\"
""",

    "main.py": """import os
import re
import json
import time
import math
import unicodedata
from typing import List, Dict, Any
from urllib.parse import urlparse
from pathlib import Path

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

import langid
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from config import ModelConfig, SYSTEM_PROMPT
from schemas import AnalysisOutput

# Initialize global variables
TRAFILATURA_AVAILABLE = False
PSUTIL_AVAILABLE = False
PYTESSERACT_AVAILABLE = False
PIL_AVAILABLE = False
PYPDF_AVAILABLE = False
PYTHON_DOCX_AVAILABLE = False
trafilatura = None

try:
    import trafilatura
    TRAFILATURA_AVAILABLE = True
except ImportError:
    TRAFILATURA_AVAILABLE = False

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

try:
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = r'D:/Project/llm_clean/tesseract/tesseract.exe'  # Ensure tesseract is in PATH

    from PIL import Image

    PIL_AVAILABLE = True
    PYTESSERACT_AVAILABLE = True
except ImportError:
    PYTESSERACT_AVAILABLE = False
    PIL_AVAILABLE = False

try:
    import PyPDF2
    PYPDF_AVAILABLE = True
except ImportError:
    PYPDF_AVAILABLE = False

try:
    from docx import Document
    PYTHON_DOCX_AVAILABLE = True
except ImportError:
    PYTHON_DOCX_AVAILABLE = False

# Single LLM instance
llm = None

def get_llm():
    \"\"\"Get or create LLM instance\"\"\"
    global llm
    if llm is None:
        try:
            llm = ChatOllama(
                model=ModelConfig.MODEL_NAME,
                temperature=ModelConfig.TEMPERATURE,
                num_ctx=ModelConfig.CONTEXT_WINDOW,
                top_p=ModelConfig.TOP_P
            )
        except Exception as e:
            print(f"Error initializing LLM: {str(e)}")
            return None
    return llm


# ======================================================
# DOCUMENT AND IMAGE EXTRACTION
# ======================================================

def extract_text_from_image(image_path: str) -> str:
    \"\"\"Extract text from image using OCR\"\"\"
    if not PYTESSERACT_AVAILABLE or not PIL_AVAILABLE:
        return "Error: pytesseract and PIL not installed. Install: pip install pytesseract pillow"
    
    try:
        if not os.path.exists(image_path):
            return f"Error: Image file not found: {image_path}"
        
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        
        if not text.strip():
            return f"Error: No text found in image {image_path}"
        
        return text.strip()
    except Exception as e:
        return f"Error extracting text from image: {str(e)}"


def extract_text_from_pdf(pdf_path: str) -> str:
    \"\"\"Extract text from PDF file\"\"\"
    if not PYPDF_AVAILABLE:
        return "Error: PyPDF2 not installed. Install: pip install PyPDF2"
    
    try:
        if not os.path.exists(pdf_path):
            return f"Error: PDF file not found: {pdf_path}"
        
        text_content = []
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)
            
            if num_pages == 0:
                return "Error: PDF file is empty"
            
            for page_num in range(num_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                if text.strip():
                    text_content.append(text)
        
        if not text_content:
            return f"Error: No text found in PDF {pdf_path}"
        
        return "\\n\\n".join(text_content).strip()
    except Exception as e:
        return f"Error extracting text from PDF: {str(e)}"


def extract_text_from_docx(docx_path: str) -> str:
    \"\"\"Extract text from DOCX file\"\"\"
    if not PYTHON_DOCX_AVAILABLE:
        return "Error: python-docx not installed. Install: pip install python-docx"
    
    try:
        if not os.path.exists(docx_path):
            return f"Error: DOCX file not found: {docx_path}"
        
        doc = Document(docx_path)
        text_content = []
        
        for para in doc.paragraphs:
            if para.text.strip():
                text_content.append(para.text)
        
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text_content.append(cell.text)
        
        if not text_content:
            return f"Error: No text found in DOCX {docx_path}"
        
        return "\\n\\n".join(text_content).strip()
    except Exception as e:
        return f"Error extracting text from DOCX: {str(e)}"


def extract_text_from_file(file_path: str) -> str:
    \"\"\"Extract text from any supported file format\"\"\"
    if not os.path.exists(file_path):
        return f"Error: File not found: {file_path}"
    
    file_ext = Path(file_path).suffix.lower()
    
    try:
        if file_ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif']:
            return extract_text_from_image(file_path)
        elif file_ext == '.pdf':
            return extract_text_from_pdf(file_path)
        elif file_ext == '.docx':
            return extract_text_from_docx(file_path)
        elif file_ext in ['.txt', '.text']:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read().strip()
                if text:
                    return text
                return "Error: TXT file is empty"
        else:
            return f"Error: Unsupported file format: {file_ext}. Supported: JPG, PNG, PDF, DOCX, TXT"
    except Exception as e:
        return f"Error extracting text: {str(e)}"


# ======================================================
# UTILITIES
# ======================================================

def clean_text(text: str) -> str:
    \"\"\"Clean and normalize text\"\"\"
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"http[s]?://\\S+|www\\.\\S+", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\\s+", " ", text).strip()


def is_url(text: str) -> bool:
    \"\"\"Check if input is a URL\"\"\"
    try:
        result = urlparse(text.strip())
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def is_file_path(text: str) -> bool:
    \"\"\"Check if input is a file path\"\"\"
    try:
        return os.path.exists(text.strip())
    except Exception:
        return False


def fetch_url_content(url: str) -> str:
    \"\"\"Fetch and extract text content from URL using trafilatura\"\"\"
    if not TRAFILATURA_AVAILABLE:
        return f"Error: trafilatura not installed"
    
    try:
        downloaded = trafilatura.fetch_url(url)
        
        if downloaded is None:
            return f"Error: Could not fetch content from {url} - check URL or network connection"
        
        extracted_text = trafilatura.extract(downloaded, include_tables=True, include_formatting=False, no_fallback=True, include_images=False, include_links=False)
        
        if extracted_text is None or len(extracted_text.strip()) == 0:
            return f"Error: Could not extract text from {url} - page may be empty or blocked"
        
        return extracted_text.strip()
    except Exception as e:
        return f"Error: {str(e)}"


def extract_json(text: str) -> dict:
    \"\"\"Extract JSON from text, handling malformed JSON\"\"\"
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No valid JSON found")
    
    json_str = text[start:end + 1]
    
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        json_str = re.sub(r',(\\s*[}\\]])', r'\\1', json_str)
        
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            json_str = json_str.replace('\\n', '\\\\n').replace('\\r', '\\\\r').replace('\\t', '\\\\t')
            
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                brace_count = 0
                in_string = False
                escape_next = False
                valid_end = -1
                
                for i, char in enumerate(json_str[start:]):
                    if escape_next:
                        escape_next = False
                        continue
                    if char == '\\\\':
                        escape_next = True
                        continue
                    if char == '"' and not escape_next:
                        in_string = not in_string
                        continue
                    if not in_string:
                        if char == '{':
                            brace_count += 1
                        elif char == '}':
                            brace_count -= 1
                            if brace_count == 0:
                                valid_end = i + 1
                                break
                
                if valid_end > 0:
                    try:
                        return json.loads(json_str[start:start + valid_end])
                    except Exception:
                        pass
                
                raise ValueError("Cannot parse JSON after all cleanup attempts")


def detect_script(text: str) -> List[Dict[str, Any]]:
    \"\"\"Detect script type and percentage usage\"\"\"
    scripts = {
        "Devanagari": (0x0900, 0x097F),
        "Tamil": (0x0B80, 0x0BFF),
        "Telugu": (0x0C00, 0x0C7F),
        "Kannada": (0x0C80, 0x0CFF),
        "Malayalam": (0x0D00, 0x0D7F),
        "Bengali": (0x0980, 0x09FF),
        "Gujarati": (0x0A80, 0x0AFF),
        "Punjabi": (0x0A00, 0x0A7F),
        "Odia": (0x0B00, 0x0B7F),
        "Roman/Latin": (0x0041, 0x005A),
    }
    
    script_counts = {name: 0 for name in scripts.keys()}
    
    for char in text:
        code = ord(char)
        for script_name, (start, end) in scripts.items():
            if start <= code <= end:
                script_counts[script_name] += 1
                break
    
    total = len([c for c in text if ord(c) > 64])
    
    detected = [(name, count) for name, count in script_counts.items() if count > 0]
    detected.sort(key=lambda x: x[1], reverse=True)
    
    result = []
    for idx, (name, count) in enumerate(detected[:2], 1):
        percentage = round((count / total * 100), 2) if total > 0 else 0
        result.append({
            f"script_detected_{idx}": name,
            f"confidence_script_{idx}": round(percentage / 100, 2)
        })
    
    return result


def get_system_metrics() -> tuple:
    \"\"\"Get system metrics: gpu_utilisation and memory_usage\"\"\"
    try:
        if PSUTIL_AVAILABLE:
            memory = psutil.virtual_memory()
            memory_usage = f"{memory.percent}%"
        else:
            memory_usage = "N/A"
    except:
        memory_usage = "N/A"
    
    gpu_util = "N/A"
    
    return gpu_util, memory_usage


# ======================================================
# LANGUAGE DETECTION
# ======================================================

def detect_language(text: str) -> tuple:
    \"\"\"Detect language and confidence\"\"\"
    try:
        lang, score = langid.classify(text)
        confidence = round(1 / (1 + math.exp(-score / 100)), 2)
    except Exception:
        lang = "en"
        confidence = 0.5
    
    return lang, confidence


# ======================================================
# MAIN ANALYSIS PIPELINE
# ======================================================

def analyze(input_data: str) -> dict:
    \"\"\"Main analysis function\"\"\"
    start = time.perf_counter()

    original_input = input_data.strip()
    
    # Get text from file, URL, or direct input
    if is_file_path(original_input):
        # If input is a file path, extract text from file
        text = extract_text_from_file(original_input)
    elif is_url(original_input):
        # If input is a URL, fetch its content
        text = fetch_url_content(original_input)
    else:
        # If input is text, don't clean it - preserve original
        text = original_input

    # Get LLM instance
    llm_instance = get_llm()
    if not llm_instance:
        return {"error": "Failed to initialize LLM"}

    # Call main analysis with system prompt
    prompt = SYSTEM_PROMPT.replace("{INPUT_TEXT}", text[:2500])
    
    parsed = {}
    try:
        response = llm_instance.invoke([HumanMessage(content=prompt)])
        raw = response.content.strip()
        
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            try:
                parsed = extract_json(raw)
            except Exception as e:
                print(f"JSON parsing error: {str(e)}")
                parsed = {}
    except Exception as e:
        print(f"LLM call failed: {str(e)}")
        parsed = {}

    if not isinstance(parsed, dict):
        parsed = {}

    # Detect language
    detected_lang, lang_confidence = detect_language(text)

    # Detect scripts
    scripts = detect_script(text)
    
    # Build language_scripts with detected language and scripts
    if not parsed.get("language_scripts"):
        language_scripts = []
        for idx, script_dict in enumerate(scripts[:2], 1):
            lang_script = {
                f"lang_detected_{idx}": detected_lang,
                f"confidence_lang": lang_confidence,
            }
            lang_script.update(script_dict)
            language_scripts.append(lang_script)
        parsed["language_scripts"] = language_scripts if language_scripts else [{}]

    # Set required fields from original input
    parsed["original_input"] = original_input

    # Set defaults
    parsed.setdefault("reasoning_summary", "")
    parsed.setdefault("translation", "")
    parsed.setdefault("transliteration", "")
    parsed.setdefault("summary", "")
    parsed.setdefault("ner", {
        "PERSON": [],
        "LOCATION": [],
        "ORGANIZATION": [],
        "PRODUCT": []
    })
    parsed.setdefault("events", [])
    parsed.setdefault("country_id", [])
    parsed.setdefault("domain", [])

    # Get system metrics
    gpu_util, memory_usage = get_system_metrics()
    parsed["gpu_utilisation"] = gpu_util
    parsed["memory_usage"] = memory_usage

    # Execution time in seconds
    parsed["execution_time_sec"] = round(
        (time.perf_counter() - start), 2
    )

    # Try to validate
    try:
        validated = AnalysisOutput(**parsed)
        return validated.model_dump()
    except Exception as e:
        print(f"Validation warning: {str(e)}")
        return parsed
""",

    "app.py": """import json
import gradio as gr
from main import analyze, extract_text_from_file


def run_analysis(text: str = None, file_path: str = None):
    \"\"\"Analyze text, URL, or uploaded file\"\"\"
    # Determine input source
    if file_path:
        # Extract text from uploaded file
        extracted = extract_text_from_file(file_path)
        if extracted.startswith("Error:"):
            return json.dumps({"error": extracted}, indent=2, ensure_ascii=False)
        input_data = extracted
    elif text and text.strip():
        input_data = text
    else:
        return json.dumps({"error": "Please enter text, provide a URL, or upload a file."}, indent=2, ensure_ascii=False)

    try:
        result = analyze(input_data)
        return json.dumps(result, indent=2, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2, ensure_ascii=False)


# Create Gradio interface
with gr.Blocks(title="Multilingual Intelligence Analyzer") as demo:
    gr.Markdown("# Indian Multilingual Intelligence Analyzer")
    gr.Markdown("Analyze text in any Indic language or English. Supports NER, translation, sentiment analysis, and more.")
    gr.Markdown("**Supports:** Direct text input, URLs, and file upload (JPG, PNG, PDF, DOCX, TXT)")
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("## Input Options")
            
            input_text = gr.Textbox(
                label="📝 Text / URL Input",
                placeholder="Paste text or URL (e.g., https://example.com/article)",
                lines=8
            )
            
            gr.Markdown("### OR")
            
            file_upload = gr.File(
                label="📄 Upload File",
                type="filepath",
                file_count="single",
                file_types=["image", ".pdf", ".docx", ".txt"]
            )
            
            gr.Markdown("**Supported formats:**\\n- Images: JPG, PNG, BMP, TIFF\\n- Documents: PDF, DOCX, TXT")
            
            analyze_btn = gr.Button("🔍 Analyze", variant="primary", size="lg")
        
        with gr.Column():
            output = gr.Code(
                label="📊 Analysis Output (JSON)",
                language="json",
                lines=35
            )
    
    gr.Markdown("---")
    gr.Markdown("### Example Inputs:")
    gr.Examples(
        examples=[
            ["OMG!! 😱 @Apple_India புது #iPhone16Pro ஆர்டர் பண்ணிட்டேன்!!! $499 சும்மா கிடையாது bro", None],
            ["नमस्ते! मैं @Microsoft_India से नया Surface Pro खरीदना चाहता हूं। लेकिन @Amazon_IN पर स्टॉक नहीं है।", None],
            ["Hello! I want to buy iPhone 15 Pro from Apple India. But Amazon India is out of stock.", None],
        ],
        inputs=[input_text, file_upload],
        outputs=output,
        fn=run_analysis,
        cache_examples=False,
    )
    
    analyze_btn.click(
        run_analysis,
        inputs=[input_text, file_upload],
        outputs=output
    )


if __name__ == "__main__":
    demo.launch()
""",
    
    "README.md": """---
title: "About Project-Unified LLM Framework"
format: html
editor: visual
---

## 🚀 Technical Overview

The system is built on a modular architecture that separates the UI, the extraction engine, the intelligence logic, and data validation.

### 1. Input Orchestration (`app.py`)

The entry point is a **Gradio-based web interface**.

-   **Hybrid Input:** It accepts raw text, web URLs, or physical files (Images, PDFs, DOCX).

-   **Real-time Processing:** The `run_analysis` function determines the input type and routes it to the appropriate extraction method in the backend.

### 2. The Extraction Engine (`main.py`)

This script handles the conversion of non-textual data into a format the AI can process:

-   **OCR (Optical Character Recognition):** Uses `pytesseract` to read text from images (JPG, PNG, etc.).

-   **Document Parsing:** Utilizes `PyPDF2` for PDF data and `python-docx` for Word documents.

-   **Web Scraping:** Uses `trafilatura` to fetch and clean content from URLs, removing noise like ads and headers.

-   **Script & Language Detection:** A custom logic layer identifies scripts based on Unicode ranges (e.g., Devanagari vs. Tamil) and uses `langid` to calculate language confidence scores.

### 3. Intelligence Logic (`config.py`)

This contains the **System Prompt**, which acts as the application's "operating manual".

-   **Master Linguist Mode:** It forces the AI to identify Romanized Indic languages (e.g., "ROMANIZED_HINDI" for "Namaste").

-   **Intelligence NER:** Implements strict rules for Entity Extraction. It distinguishes between a PERSON and an ORGANIZATION by checking for brand markers like `@Apple_India` or `@Zomato`.

-   **Domain Identification:** Restricts the AI to specific security-focused domains (Law and Order, Extremism, etc.) and filters out low-confidence results (anything ≤ 0.3).

### 4. Validation & Metrics (`schemas.py` & `main.py`)

-   **Pydantic Schemas:** Every response from the AI is validated against `AnalysisOutput` to ensure the JSON structure is intact and follows strict data types.

-   **Performance Monitoring:** The system tracks execution time and system resource usage (RAM/GPU) via `psutil`.

## 🛠️ Setup & Installation

### Prerequisites

1.  **Ollama:** [Download](https://ollama.com/) and run `ollama pull qwen2.5:7b`.

2.  **Tesseract OCR:** Install Tesseract on your OS. Update the path in `main.py`: `pytesseract.pytesseract.tesseract_cmd = r'YOUR_PATH_TO_TESSERACT.EXE'`

## 🚦 How to Use

1.  Run the application: `gradio app.py`. (Useful for hot-reloading)

2.  Open the local URL (usually `http://127.0.0.1:7860`).

3.  Choose an input method:

    -   **Text:** Paste mixed-language social media posts.

    -   **URL:** Paste a news article link.

    -   **File:** Upload a scanned document or PDF report.

4.  Click **Analyze** to generate the JSON intelligence output.
"""
}

# Create a project folder if desired, otherwise create in current dir
project_dir = "Unified_LLM_Framework"
if not os.path.exists(project_dir):
    os.makedirs(project_dir)

print(f"Created project directory: {project_dir}")

for filename, content in files.items():
    file_path = os.path.join(project_dir, filename)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created file: {file_path}")

print("\nAll files created successfully!")