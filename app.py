# from flask import Flask, render_template, request, jsonify
# import os
# import base64
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types

# # --- 1. Setup ---
# load_dotenv()
# app = Flask(__name__)

# # --- 2. Historical Data Configuration ---

# LOCATION_INFO = {
#     "อนุสาวรีย์ประชาธิปไตย": {
#         "prompt_key": "Democracy Monument",
#         "desc_60s": "ตัวอนุสาวรีย์สีครีมปูนชัดเจน พานรัฐธรรมนูญสีโลหะรมดำ ประตูสีแดงชาด อาคารราชดำเนินสีส้มอิฐ ถนนกว้างไร้เส้นจราจร"
#     },
#     # [ปรับปรุงใหม่] แก้ไขคำอธิบายให้ตรงกับ Prompt ใหม่ที่ตัดโปสเตอร์ออก
#     "ศาลาเฉลิมกรุง": {
#         "prompt_key": "Sala Chalermkrung",
#         "desc_60s": "โรงมหรสพหลวงยุคโก๋หลังวัง อาคารสีขาวครีมที่มีคราบฝน โดดเด่นด้วย 'คัตเอาท์ยักษ์วาดมือ' เรื่อง 'บางกอกทวิกาล' หน้าโรง พร้อมดารานำชายสองสไตล์ บรรยากาศรอบข้างคึกคักด้วยวัยรุ่นยุค 60s รถแท็กซี่เฟียต และรถรางวิ่งผ่านหน้าโรง"
#     },
#     "เสาชิงช้า & วัดสุทัศน์": {
#         "prompt_key": "Giant Swing",
#         "desc_60s": "เสาชิงช้ามีฐานปูนชัดเจน รถวิ่งอ้อมฐานห้ามลอดผ่าน ไม่มีรถราง ถนนลูกรัง วัดสุทัศน์ดูเก่าแก่ตามกาลเวลา"
#     },
#     "เยาวราช": {
#         "prompt_key": "Yaowarat",
#         "desc_60s": "รถรางโปร่งแบบเปิดข้างวิ่งชิดขอบทาง ป้ายร้านค้าแนบตึกไม่ยื่นรกตา ตึกแถวเก่าแก่ บรรยากาศการค้าขายแบบดั้งเดิม"
#     },
#     "ถนนข้าวสาร": {
#         "prompt_key": "Khaosan Road",
#         "desc_60s": "ชุมชนบางลำพูย่านค้าข้าวสาร ห้องแถวไม้ประตูบานเฟี้ยม มีกระสอบข้าววางหน้าร้าน บรรยากาศเงียบสงบแบบย่านพักอาศัย ไม่ใช่ย่านท่องเที่ยว"
#     },
#     "ป้อมพระสุเมรุ": {
#         "prompt_key": "Phra Sumen Fort",
#         "desc_60s": "ป้อมสีขาวขุ่นทรุดโทรมมีคราบตะไคร่ บ้านเรือนไม้สังกะสีสร้างเบียดเสียดติดตัวป้อม ไม่เห็นมุมคลองมากนัก ไม่มีสวนสาธารณะ"
#     },
#     "สนามหลวง": {
#         "prompt_key": "Sanam Luang",
#         "desc_60s": "ตลาดนัดสนามหลวง พื้นดินแดงปนหญ้าแห้ง ร่มผ้าใบสีขาวสลับแดง/น้ำเงิน รถเข็นขายน้ำอ้อยสีฟ้า ว่าวไทยลอยเต็มฟ้า ฉากหลังวัดพระแก้ว"
#     },
#     "พิพิธภัณฑสถานแห่งชาติ": {
#         "prompt_key": "National Museum",
#         "desc_60s": "อาคารทรงไทยสีขาวหมองมีคราบตะไคร่ดำ สภาพรกรั้วด้วยต้นไม้ใหญ่เหมือนวัดป่า ถนนหน้าพระธาตุลาดยางเงียบสงบ รั้วเหล็กดัดหัวลูกศร"
#     }
# }

# # --- 3. The Master Prompt Database ---

# LOCATION_PROMPTS = {
#     "Democracy Monument": """
#         **TASK:** Photorealistic Reconstruction of 1960s Democracy Monument.
#         **STRUCTURAL LOCK:** Maintain the original perspective and monument geometry 100%.

#         **VISUAL ELEMENTS:**
#         - **Main Concrete Structure:** The four wing structures and the central turret column are **Matte Cement / Off-White Cream color**. **DO NOT** make the concrete wings look black, smoked, or dirty.
#         - **The Pedestal Tray (Phan):** **ONLY** the central tray carrying the constitution at the very top is **Dark Black Oxidized Metal / Bronze**.
#         - **The Doors:** The specific doors at the base of the central turret are **Red Ochre / Deep Red**.
#         - **Sculptures:** The bas-relief sculptures at the base of the wings are **Cement Color** (same as the wings).
#         - **Surroundings:** Flanking buildings along Ratchadamnoen Avenue are **Terracotta Brick Orange / Burnt Orange**.
#         - **Street:** Wide asphalt, coarse texture. **NO traffic lines**. 
#         - **Vehicles:** **White 'Nai Lert' Buses** (Rounded body). Vintage cars.
#         - **Atmosphere:** Bright daylight, clear visibility, historical film grain.
#     """,

#     "Sala Chalermkrung": """
#         **TASK:** Create a photorealistic color photograph of Sala Chalermkrung Theatre in Bangkok, circa 1967.
#         **STRUCTURE LOCK (CRITICAL):** - **KEEP THE ROOF SIGN:** The wire-frame metal structure reading "ศาลาเฉลิมกรุง" on the roof MUST remain structurally identical to the input image. Do not change its shape.
#         - **Modify Facade Only:** Apply the vintage aesthetic to the building walls and street level.
        
#         **THE MOVIE POSTER INJECTION (MANDATORY):**
#         - **Action:** Overlay a massive, hand-painted oil cut-out billboard on the front facade (covering the entrance area).
#         - **Poster Content:** A Thai movie titled "**บางกอกทวิกาล**" (Bangkok EraVision).
#         - **Visuals on Poster:**
#             1. Actor 1: A **MUSCULAR, bulky man** in a suit wearing **GLASSES** (M.R. Mod-Or-Por style).
#             2. Actor 2: A **SLIM, handsome man** in a suit with **Middle-part hair** (Nattapat style).
#             3. Director credit: "Tor-Tum".
#         - **Style:** 1960s Thai Cinema Art, vivid colors, dramatic brush strokes.

#         **1960s STREET LEVEL:**
#         - **Building:** Weathered Creamy White concrete walls with rain stains.
#         - **Traffic:** **TRAM TRACKS** on the road. A Yellow/Red Tram passing by. Vintage Taxis (Fiat/Austin).
#         - **Crowd:** Teenagers in 60s fashion (Elvis hair, high buns).
        
#         **NEGATIVE PROMPT:** LED displays, Modern glass doors, BTS, Modern cars.
#     """,

#     "Giant Swing": """
#         **TASK:** Photorealistic Reconstruction of The Giant Swing (1965).
#         **STRUCTURAL LOCK:** Keep the exact perspective.

#         **VISUAL ELEMENTS:**
#         - **The Swing Structure:** - **Vibrant Red Teak Logs**. 
#             - **CRITICAL:** The swing sits on a **Raised Stone Plinth/Base**. 
#             - **CRITICAL:** **NO VEHICLES driving underneath the swing**. Traffic goes AROUND the base.
#         - **Traffic:** - **REMOVE TRAMS**. No trams visible in this scene. 
#             - Few vintage cars driving around the perimeter.
#         - **Context:** - Wat Suthat in the background must look **aged, weathered, and historically accurate** (not pristine/renovated).
#             - Surrounding area is residential wooden houses, unpaved or rough asphalt roads.
#     """,

#     "Yaowarat": """
#         **TASK:** Photorealistic Reconstruction of Yaowarat Road (1968).
#         **CONTEXT:** Chinatown.

#         **VISUAL ELEMENTS:**
#         - **Signage:** - Signs are **NOT projecting/jutting out far** into the street. 
#             - Most signs are hung **flat against the building facades** or cloth banners.
#             - Less density of neon than modern times.
#         - **Architecture:** - Old shophouses, aged concrete, not the modern renovated look.
#         - **Transport - TRAM:** - **Tram runs CLOSE TO THE CURB/SIDE**, NOT in the middle.
#             - **Tram Type:** **Open-sided carriage** (airy, bench seating), NOT an enclosed solid train.
#         - **Atmosphere:** Hazy, dusty, busy market but less chaotic overhead than today.
#     """,

#     "Khaosan Road": """
#         **TASK:** Photorealistic Reconstruction of Bang Lamphu / Khaosan Road (1962).
#         **CONTEXT:** A quiet **Rice Trading Residential Community**. NOT a tourist street.

#         **VISUAL ELEMENTS:**
#         - **Architecture:** **Wooden Row Houses** (2 stories) mixed with concrete shophouses.
#         - **Storefronts:** **"Baan Fiam"** (Accordion wooden plank doors).
#         - **Props:** Piles of **Hemp Rice Sacks** stacked in front. White rice dust on the ground. Large glass jars with biscuits.
#         - **Signage:** Local Thai signs (e.g., "S. Thammapakdi"). **NO English bars/hostel signs.**
#         - **Activity:** Children playing with bicycle tires. Quiet, domestic vibe.
#     """,

#     "Phra Sumen Fort": """
#         **TASK:** Photorealistic Reconstruction of Phra Sumen Fort (1960).
#         **CRITICAL:** **NO MODERN PARK. NO LAWN.**

#         **VISUAL ELEMENTS:**
#         - **The Fort:** - **Dilapidated and Weathered**. White plaster is heavily stained with **Green Moss and Black Algae**.
#             - Looks ancient and neglected.
#         - **Viewpoint:** - **Minimize the canal view**. Focus on the land side.
#         - **Surroundings:** - **Encroachment:** Ramshackle **wooden houses and community dwellings** are built TIGHTLY against the fort walls.
#             - Ground is **Mud and Dirt**.
#     """,

#     "Sanam Luang": """
#         **TASK:** Photorealistic Reconstruction of Sanam Luang (Weekend Market 1968).

#         **VISUAL ELEMENTS:**
#         - **Ground:** **Red Dirt (Sanarm Chai)** mixed with dry patchy grass. Uneven surface.
#         - **Market:** Sea of **Striped Canvas Parasols** (Red/White/Blue).
#         - **Props:** **Light Blue Wooden Pushcarts** (Sugarcane). Cardboard boxes on the ground.
#         - **Sky:** **Thai Kites** (Snake, Chula, Pakpao) flying.
#         - **Backdrop:** Grand Palace (White walls, Gold spires).
#     """,

#     "National Museum": """
#         **TASK:** Photorealistic Reconstruction of National Museum (1960).

#         **VISUAL ELEMENTS:**
#         - **Atmosphere:** "Temple in the Forest". Quiet, overgrown, ancient.
#         - **Building:** Traditional Thai style. Walls are **Off-White with Heavy Black Mold**. Dark weathered roof tiles.
#         - **Landscape:** **Dense Trees** casting deep shadows.
#         - **Ground:** **Dirt paths/Gravel**. Unpaved.
#         - **Fence:** **Spearhead Iron Fence** (Black/Rusty).
#     """
# }

# # --- 4. Helper Functions ---

# def get_client():
#     api_key = os.getenv("GEMINI_API_KEY")
#     if not api_key:
#         raise ValueError("GEMINI_API_KEY not found")
#     return genai.Client(api_key=api_key)

# def step1_analyze(client, img_bytes):
#     # Analyze Structure (Using Flash for accuracy)
#     prompt = """
#     Analyze this image specifically for a historical reconstruction.
#     1. Identify the Main Subject and its EXACT geometry/shape.
#     2. Analyze the Camera Perspective (Eye-level, vanishing points).
#     3. Identify distinctive features that MUST be preserved (e.g., specific roof signs, building outlines).
#     4. Output a concise description of the geometry to serve as a 'skeleton' for the new image.
#     """
#     try:
#         response = client.models.generate_content(
#             model="gemini-2.0-flash", 
#             contents=[prompt, types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg")]
#         )
#         return response.text
#     except Exception as e:
#         print(f"Analysis Error: {e}")
#         return "Maintain original perspective and main building geometry."

# def step2_generate(client, structure_desc, location_key, original_img_bytes):
#     specific_prompt = LOCATION_PROMPTS.get(location_key, "")
    
#     # Constructing the Master Prompt
#     final_prompt = f"""
#     {specific_prompt}
    
#     **RECONSTRUCTION INSTRUCTIONS:**
#     - **Base Structure:** Reconstruct the scene based on this geometry description: "{structure_desc}".
#     - **Perspective:** You MUST match the camera angle exactly to the original image.
#     - **Authenticity:** Prioritize historical accuracy over aesthetics. 
#     - **Details:** Ensure all specific materials (colors, textures) mentioned in the prompt are rendered strictly.
    
#     **VISUAL STYLE:**
#     - Photorealistic 1960s film photography (Kodachrome look).
#     - Weathered, authentic textures (Mold, Dust, Rust).
    
#     **NEGATIVE PROMPT (STRICTLY AVOID):**
#     - Modern cars (post-1970).
#     - Air conditioners.
#     - Concrete electrical poles.
#     - LED screens/Digital billboards.
#     - Tourists in modern clothes.
#     - Clean manicured parks (especially for Fort/Museum).
#     - Prominent Western Brand Logos (Coca-Cola, Mercedes, etc - keep generic).
#     - **For Giant Swing:** NO vehicles under the swing, NO trams.
#     """
    
#     try:
#         # --- Using nano-banana-pro-preview as requested ---
#         model_name = "nano-banana-pro-preview" 
#         print(f"--- 🍌 Processing with Model: {model_name} ---")
        
#         response = client.models.generate_content(
#             model=model_name, 
#             contents=[final_prompt], # Sending TEXT ONLY
#             config=types.GenerateContentConfig(
#                 response_modalities=["IMAGE"], # Force Image Response
#                 temperature=0.3,
#                 safety_settings=[
#                     types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
#                     types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
#                     types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
#                     types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
#                 ]
#             )
#         )
        
#         for part in response.candidates[0].content.parts:
#             if part.inline_data:
#                 return part.inline_data.data
        
#         print("Model returned no image data.")
#         return None

#     except Exception as e:
#         print(f"Generation Error with {model_name}: {e}")
#         return None

# # --- 5. Routes ---
# @app.route('/')
# def index():
#     return render_template('index.html', locations=list(LOCATION_INFO.keys()))

# @app.route('/process', methods=['POST'])
# def process_image():
#     try:
#         if 'image' not in request.files or 'location' not in request.form:
#             return jsonify({'error': 'Missing data'}), 400
        
#         file = request.files['image']
#         location = request.form['location']
        
#         if location not in LOCATION_INFO:
#             return jsonify({'error': 'Invalid location'}), 400

#         prompt_key = LOCATION_INFO[location]['prompt_key']
#         img_bytes = file.read()
#         client = get_client()
        
#         # Step 1: Analyze Structure
#         structure = step1_analyze(client, img_bytes)
        
#         # Step 2: Generate
#         result_bytes = step2_generate(client, structure, prompt_key, img_bytes)
        
#         if result_bytes:
#             result_b64 = base64.b64encode(result_bytes).decode('utf-8')
#             return jsonify({
#                 'image': f"data:image/png;base64,{result_b64}",
#                 'location_name': location,
#                 'description': LOCATION_INFO[location]['desc_60s']
#             })
#         else:
#             return jsonify({'error': 'Generation failed (AI returned no image)'}), 500

#     except Exception as e:
#         print(f"Error: {e}")
#         return jsonify({'error': str(e)}), 500

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)


from flask import Flask, render_template, request, jsonify
import os
import base64
from dotenv import load_dotenv
from google import genai
from google.genai import types

# --- 1. Setup ---
load_dotenv()
app = Flask(__name__)

# --- 2. Historical Data Configuration ---

# ข้อมูลคำบรรยายภาษาไทย (สำหรับแสดงผลหน้าเว็บ)
LOCATION_INFO = {
    "อนุสาวรีย์ประชาธิปไตย": {
        "prompt_key": "Democracy Monument",
        "desc_60s": "ตัวอนุสาวรีย์สีครีมปูนชัดเจน พานรัฐธรรมนูญสีโลหะรมดำ ประตูสีแดงชาด อาคารราชดำเนินสีส้มอิฐ ถนนกว้างไร้เส้นจราจร"
    },
    "ศาลาเฉลิมกรุง": {
        "prompt_key": "Sala Chalermkrung",
        "desc_60s": "โรงมหรสพหลวงยุคโก๋หลังวัง อาคารสีขาวครีมที่มีคราบฝน โดดเด่นด้วย 'คัตเอาท์ยักษ์วาดมือ' เรื่อง 'บางกอกทวิกาล' หน้าโรง พร้อมดารานำชายสองสไตล์ บรรยากาศรอบข้างคึกคักด้วยวัยรุ่นยุค 60s รถแท็กซี่เฟียต และรถรางวิ่งผ่านหน้าโรง"
    },
    "เสาชิงช้า & วัดสุทัศน์": {
        "prompt_key": "Giant Swing",
        "desc_60s": "เสาชิงช้ามีฐานปูนชัดเจน รถวิ่งอ้อมฐานห้ามลอดผ่าน ไม่มีรถราง ถนนลูกรัง วัดสุทัศน์ดูเก่าแก่ตามกาลเวลา"
    },
    "เยาวราช": {
        "prompt_key": "Yaowarat",
        "desc_60s": "รถรางโปร่งแบบเปิดข้างวิ่งชิดขอบทาง ป้ายร้านค้าแนบตึกไม่ยื่นรกตา ตึกแถวเก่าแก่ บรรยากาศการค้าขายแบบดั้งเดิม"
    },
    "ถนนข้าวสาร": {
        "prompt_key": "Khaosan Road",
        "desc_60s": "ชุมชนบางลำพูย่านค้าข้าวสาร ห้องแถวไม้ประตูบานเฟี้ยม มีกระสอบข้าววางหน้าร้าน บรรยากาศเงียบสงบแบบย่านพักอาศัย ไม่ใช่ย่านท่องเที่ยว"
    },
    "ป้อมพระสุเมรุ": {
        "prompt_key": "Phra Sumen Fort",
        "desc_60s": "ป้อมสีขาวขุ่นทรุดโทรมมีคราบตะไคร่ บ้านเรือนไม้สังกะสีสร้างเบียดเสียดติดตัวป้อม ไม่เห็นมุมคลองมากนัก ไม่มีสวนสาธารณะ"
    },
    "สนามหลวง": {
        "prompt_key": "Sanam Luang",
        "desc_60s": "ตลาดนัดสนามหลวง พื้นดินแดงปนหญ้าแห้ง ร่มผ้าใบสีขาวสลับแดง/น้ำเงิน รถเข็นขายน้ำอ้อยสีฟ้า ว่าวไทยลอยเต็มฟ้า ฉากหลังวัดพระแก้ว"
    },
    "พิพิธภัณฑสถานแห่งชาติ": {
        "prompt_key": "National Museum",
        "desc_60s": "อาคารทรงไทยสีขาวหมองมีคราบตะไคร่ดำ สภาพรกรั้วด้วยต้นไม้ใหญ่เหมือนวัดป่า ถนนหน้าพระธาตุลาดยางเงียบสงบ รั้วเหล็กดัดหัวลูกศร"
    }
}

# --- The Master Prompt Database (Strict Historical Accuracy & Structure Lock) ---
LOCATION_PROMPTS = {
    "Democracy Monument": """
         **TASK:** Photorealistic Reconstruction of 1960s Democracy Monument.
         **STRUCTURAL LOCK:** Maintain the original perspective and monument geometry 100%.

         **VISUAL ELEMENTS:**
         - **Main Concrete Structure:** The four wing structures and the central turret column are **Matte Cement / Off-White Cream color**. **DO NOT** make the concrete wings look black, smoked, or dirty.
         - **The Pedestal Tray (Phan):** **ONLY** the central tray carrying the constitution at the very top is **Dark Black Oxidized Metal / Bronze**.
         - **The Doors:** The specific doors at the base of the central turret are **Red Ochre / Deep Red**.
         - **Sculptures:** The bas-relief sculptures at the base of the wings are **Cement Color** (same as the wings).
         - **Surroundings:** Flanking buildings along Ratchadamnoen Avenue are **Terracotta Brick Orange / Burnt Orange**.
         - **Street:** Wide asphalt, coarse texture. **NO traffic lines**. 
         - **Vehicles:** **White 'Nai Lert' Buses** (Rounded body). Vintage cars.
         - **Atmosphere:** Bright daylight, clear visibility, historical film grain.
     """,

    "Sala Chalermkrung": """
        **TASK:** Create a photorealistic color photograph of Sala Chalermkrung Theatre in Bangkok, circa 1967.
        **STRUCTURE LOCK (CRITICAL):** - **KEEP THE ROOF SIGN:** The wire-frame metal structure reading "ศาลาเฉลิมกรุง" on the roof MUST remain structurally identical to the input image. Do not change its shape.
        - **Modify Facade Only:** Apply the vintage aesthetic to the building walls and street level.
        
        **THE MOVIE POSTER INJECTION (MANDATORY):**
        - **Action:** Overlay a massive, hand-painted oil cut-out billboard on the front facade (covering the entrance area).
        - **Poster Content:** A Thai movie titled "**บางกอกทวิกาล**" (Bangkok EraVision).
        - **Visuals on Poster:**
            1. Actor 1: A **MUSCULAR, bulky man** in a suit wearing **GLASSES** (M.R. Mod-Or-Por style).
            2. Actor 2: A **SLIM, handsome man** in a suit with **Middle-part hair** (Nattapat style).
            3. Director credit: "Tor-Tum".
        - **Style:** 1960s Thai Cinema Art, vivid colors, dramatic brush strokes.

        **1960s STREET LEVEL:**
        - **Building:** Weathered Creamy White concrete walls with rain stains.
        - **Traffic:** **TRAM TRACKS** on the road. A Yellow/Red Tram passing by. Vintage Taxis (Fiat/Austin).
        - **Crowd:** Teenagers in 60s fashion (Elvis hair, high buns).
        
        **NEGATIVE PROMPT:** LED displays, Modern glass doors, BTS, Modern cars.
    """,

    "Giant Swing": """
        **TASK:** Photorealistic Reconstruction of The Giant Swing (1965).
        **STRUCTURAL LOCK:** Keep the exact perspective.

        **VISUAL ELEMENTS:**
        - **The Swing Structure:** - **Vibrant Red Teak Logs**. 
            - **CRITICAL:** The swing sits on a **Raised Stone Plinth/Base**. 
            - **CRITICAL:** **NO VEHICLES driving underneath the swing**. Traffic goes AROUND the base.
        - **Traffic:** - **REMOVE TRAMS**. No trams visible in this scene. 
            - Few vintage cars driving around the perimeter.
        - **Context:** - Wat Suthat in the background must look **aged, weathered, and historically accurate** (not pristine/renovated).
            - Surrounding area is residential wooden houses, unpaved or rough asphalt roads.
    """,

    "Yaowarat": """
        **TASK:** Photorealistic Reconstruction of Yaowarat Road (1968).
        **CONTEXT:** Chinatown.

        **VISUAL ELEMENTS:**
        - **Signage:** - Signs are **NOT projecting/jutting out far** into the street. 
            - Most signs are hung **flat against the building facades** or cloth banners.
            - Less density of neon than modern times.
        - **Architecture:** - Old shophouses, aged concrete, not the modern renovated look.
        - **Transport - TRAM:** - **Tram runs CLOSE TO THE CURB/SIDE**, NOT in the middle.
            - **Tram Type:** **Open-sided carriage** (airy, bench seating), NOT an enclosed solid train.
        - **Atmosphere:** Hazy, dusty, busy market but less chaotic overhead than today.
    """,

    "Khaosan Road": """
        **TASK:** Photorealistic Reconstruction of Bang Lamphu / Khaosan Road (1962).
        **CONTEXT:** A quiet **Rice Trading Residential Community**. NOT a tourist street.

        **VISUAL ELEMENTS:**
        - **Architecture:** **Wooden Row Houses** (2 stories) mixed with concrete shophouses.
        - **Storefronts:** **"Baan Fiam"** (Accordion wooden plank doors).
        - **Props:** Piles of **Hemp Rice Sacks** stacked in front. White rice dust on the ground. Large glass jars with biscuits.
        - **Signage:** Local Thai signs (e.g., "S. Thammapakdi"). **NO English bars/hostel signs.**
        - **Activity:** Children playing with bicycle tires. Quiet, domestic vibe.
    """,

    "Phra Sumen Fort": """
        **TASK:** Photorealistic Reconstruction of Phra Sumen Fort (1960).
        **CRITICAL:** **NO MODERN PARK. NO LAWN.**

        **VISUAL ELEMENTS:**
        - **The Fort:** - **Dilapidated and Weathered**. White plaster is heavily stained with **Green Moss and Black Algae**.
            - Looks ancient and neglected.
        - **Viewpoint:** - **Minimize the canal view**. Focus on the land side.
        - **Surroundings:** - **Encroachment:** Ramshackle **wooden houses and community dwellings** are built TIGHTLY against the fort walls.
            - Ground is **Mud and Dirt**.
    """,

    "Sanam Luang": """
        **TASK:** Photorealistic Reconstruction of Sanam Luang (Weekend Market 1968).

        **VISUAL ELEMENTS:**
        - **Ground:** **Red Dirt (Sanarm Chai)** mixed with dry patchy grass. Uneven surface.
        - **Market:** Sea of **Striped Canvas Parasols** (Red/White/Blue).
        - **Props:** **Light Blue Wooden Pushcarts** (Sugarcane). Cardboard boxes on the ground.
        - **Sky:** **Thai Kites** (Snake, Chula, Pakpao) flying.
        - **Backdrop:** Grand Palace (White walls, Gold spires).
    """,

    "National Museum": """
        **TASK:** Photorealistic Reconstruction of National Museum (1960).

        **VISUAL ELEMENTS:**
        - **Atmosphere:** "Temple in the Forest". Quiet, overgrown, ancient.
        - **Building:** Traditional Thai style. Walls are **Off-White with Heavy Black Mold**. Dark weathered roof tiles.
        - **Landscape:** **Dense Trees** casting deep shadows.
        - **Ground:** **Dirt paths/Gravel**. Unpaved.
        - **Fence:** **Spearhead Iron Fence** (Black/Rusty).
    """
}

# --- 3. Helper Functions ---

def get_client():
    # ตรวจสอบ API Key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables")
    return genai.Client(api_key=api_key)

def step1_analyze(client, img_bytes):
    # วิเคราะห์โครงสร้างภาพเพื่อล็อคมุมกล้องและองค์ประกอบหลัก
    prompt = """
    Analyze the precise geometry, camera angle, and structural layout of this image.
    Identify the main building outlines, the vanishing point, and the horizon line.
    We need to preserve this exact composition for a strict image-to-image transformation.
    """
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", # ใช้ Model ที่เก่งเรื่อง Vision Analysis
            contents=[prompt, types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg")]
        )
        return response.text
    except Exception as e:
        print(f"Analysis Error: {e}")
        return "Keep the original perspective."

def step2_generate(client, structure_desc, location_key, original_img_bytes):
    specific_prompt = LOCATION_PROMPTS.get(location_key, "")
    
    # Master Prompt ที่เน้นความสมจริงและตัดทอนความเป็น AI
    # เพิ่มคำสั่งเรื่อง Film Stock เพื่อให้ภาพดูเหมือนถ่ายด้วยฟิล์มยุคเก่าจริงๆ
    final_prompt = f"""
    {specific_prompt}
    
    **GEOMETRY & COMPOSITION CONSTRAINT:**
    - Reference Image Analysis: {structure_desc}
    - **DO NOT** change the camera angle, lens distortion, or the position of main buildings.
    - The output must layer perfectly over the original image geometry.

    **VISUAL AESTHETICS (KODACHROME ERA):**
    - **Film Stock:** Imitate **Kodachrome 64** or **Ektachrome** slide film.
    - **Color Grading:** Warm, slightly yellow-red cast, rich greens, high contrast shadows (Tropical Hard Light).
    - **Texture:** Add subtle **film grain**, slight softness (no digital sharpening).
    - **Realism:** Avoid "AI smoothness" or "plastic skin". Surfaces should look dusty, weathered, and lived-in.
    """
    
    try:
        # ใช้ Model ที่รองรับ Image Generation (Imagen 3 ผ่าน Gemini API)
        # หมายเหตุ: ชื่อ model อาจต้องเปลี่ยนตามสิทธิ์การเข้าถึงของคุณ เช่น 'imagen-3.0-generate-001'
        response = client.models.generate_content(
            model="nano-banana-pro-preview", 
            contents=[
                final_prompt, 
                types.Part.from_bytes(data=original_img_bytes, mime_type="image/jpeg")
            ],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"],
                temperature=0.4 # ลด creativity ลงเพื่อให้คงโครงสร้างภาพเดิมไว้
            )
        )
        
        for part in response.candidates[0].content.parts:
            if part.inline_data:
                return part.inline_data.data
        return None
    except Exception as e:
        print(f"Generation Error: {e}")
        return None

# --- 4. Routes ---
@app.route('/')
def index():
    return render_template('index.html', locations=list(LOCATION_INFO.keys()))

@app.route('/process', methods=['POST'])
def process_image():
    try:
        if 'image' not in request.files or 'location' not in request.form:
            return jsonify({'error': 'Missing data'}), 400
        
        file = request.files['image']
        location = request.form['location']
        
        if location not in LOCATION_INFO:
            return jsonify({'error': 'Invalid location'}), 400

        prompt_key = LOCATION_INFO[location]['prompt_key']
        img_bytes = file.read()
        client = get_client()
        
        # Step 1: Analyze Structure (เพื่อล็อคมุมกล้อง)
        structure = step1_analyze(client, img_bytes)
        
        # Step 2: Generate 1960s Image
        result_bytes = step2_generate(client, structure, prompt_key, img_bytes)
        
        if result_bytes:
            result_b64 = base64.b64encode(result_bytes).decode('utf-8')
            return jsonify({
                'image': f"data:image/png;base64,{result_b64}",
                'location_name': location,
                'description': LOCATION_INFO[location]['desc_60s']
            })
        else:
            return jsonify({'error': 'Generation failed or Model not supported'}), 500

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)