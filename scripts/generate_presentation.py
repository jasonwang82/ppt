#!/usr/bin/env python3
"""
Tencent Cloud Presentation Generator
Creates beautiful Tencent Cloud themed presentations from slide structure JSON
"""

import json
import sys
import os
from pathlib import Path
from typing import List, Dict, Any

# Tencent Cloud Brand Colors
COLORS = {
    'primary': '#006EFF',
    'deep_blue': '#0052D9',
    'light_blue': '#E0EBFF',
    'tech_green': '#00A870',
    'energy_orange': '#FF6A00',
    'alert_red': '#E34D59',
    'dark_gray': '#1F2329',
    'medium_gray': '#4E5969',
    'light_gray': '#86909C',
    'bg_gray': '#F2F3F5',
    'white': '#FFFFFF'
}

def get_css_template():
    """Generate CSS template with color variables and Alimama fonts"""
    return f"""
/* Tencent Cloud Design System with Alimama Fonts */
:root {{
  --primary: {COLORS['primary']};
  --deep-blue: {COLORS['deep_blue']};
  --light-blue: {COLORS['light_blue']};
  --tech-green: {COLORS['tech_green']};
  --energy-orange: {COLORS['energy_orange']};
  --dark-gray: {COLORS['dark_gray']};
  --medium-gray: {COLORS['medium_gray']};
  --light-gray: {COLORS['light_gray']};
  --bg-gray: {COLORS['bg_gray']};
  --white: {COLORS['white']};
}}

/* Alimama Font Face Declarations */
@font-face {{
  font-family: 'Alimama ShuHeiTi';
  src: local('Alimama ShuHeiTi'), local('AlimamaShuHeiTi');
  font-weight: 400;
  font-style: normal;
}}

@font-face {{
  font-family: 'Alimama ShuHeiTi';
  src: local('Alimama ShuHeiTi Bold'), local('AlimamaShuHeiTi-Bold');
  font-weight: 700;
  font-style: normal;
}}

@font-face {{
  font-family: 'Alimama ShuHeiTi';
  src: local('Alimama ShuHeiTi Heavy'), local('AlimamaShuHeiTi-Heavy');
  font-weight: 900;
  font-style: normal;
}}

body {{
  width: 960px;
  height: 540px;
  margin: 0;
  padding: 0;
  font-family: 'Alimama ShuHeiTi', 'Microsoft YaHei', -apple-system, 'Segoe UI', 'Inter', sans-serif;
  color: var(--dark-gray);
  overflow: hidden;
}}

.slide {{
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
}}

/* Title Slide - Main presentation title with heavy weight */
.title-slide {{
  background: linear-gradient(135deg, var(--primary) 0%, var(--deep-blue) 100%);
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 80px;
}}

.title-slide h1 {{
  font-size: 56px;
  font-weight: 900;  /* Heavy/Black - 微软粗体 for maximum impact */
  color: var(--white);
  margin: 0 0 30px 0;
  line-height: 1.2;
  letter-spacing: -0.02em;
}}

.title-slide p {{
  font-size: 24px;
  font-weight: 400;
  font-style: italic;  /* 斜体 for subtle emphasis */
  color: var(--light-blue);
  margin: 0;
  line-height: 1.6;
}}

/* Section Slide - Section dividers with bold typography */
.section-slide {{
  background: linear-gradient(to right, var(--primary) 0%, var(--deep-blue) 100%);
  justify-content: center;
  align-items: flex-start;
  padding: 80px;
}}

.section-slide h1 {{
  font-size: 48px;
  font-weight: 900;  /* Heavy/Black - 微软粗体 */
  color: var(--white);
  margin: 0;
  line-height: 1.2;
  letter-spacing: -0.01em;
}}

.section-slide p {{
  font-size: 20px;
  font-weight: 400;
  font-style: italic;  /* 斜体 for description */
  color: var(--light-blue);
  margin: 20px 0 0 0;
  line-height: 1.6;
}}

/* Content Slide - Main content with bold headers */
.content-slide {{
  background: var(--white);
  padding: 50px 60px;
}}

.content-slide .header {{
  border-bottom: 3px solid var(--primary);
  padding-bottom: 15px;
  margin-bottom: 30px;
}}

.content-slide h2 {{
  font-size: 36px;
  font-weight: 700;  /* Bold - 粗体 for headers */
  color: var(--dark-gray);
  margin: 0;
  letter-spacing: -0.01em;
}}

.content-slide .content {{
  display: flex;
  gap: 40px;
}}

.content-slide .text-content {{
  flex: 1;
}}

.content-slide ul {{
  margin: 0;
  padding: 0;
  list-style: none;
}}

.content-slide li {{
  font-size: 20px;
  font-weight: 400;  /* Regular weight for body */
  color: var(--medium-gray);
  margin: 15px 0;
  padding-left: 30px;
  position: relative;
  line-height: 1.5;
}}

.content-slide li:before {{
  content: '';
  position: absolute;
  left: 0;
  top: 8px;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--primary);
}}

.content-slide li strong,
.content-slide li b {{
  font-weight: 700;  /* Bold - 粗体 for emphasis within text */
  color: var(--dark-gray);
}}

.content-slide li em,
.content-slide li i {{
  font-style: italic;  /* 斜体 for subtle emphasis */
  font-weight: 400;
}}

.content-slide p {{
  font-size: 18px;
  font-weight: 400;
  color: var(--medium-gray);
  line-height: 1.6;
  margin: 15px 0;
}}

.content-slide p strong,
.content-slide p b {{
  font-weight: 700;  /* Bold - 粗体 */
  color: var(--dark-gray);
}}

.content-slide p em,
.content-slide p i {{
  font-style: italic;  /* 斜体 */
}}

.content-slide .image-container {{
  flex: 0 0 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}}

.content-slide img {{
  max-width: 100%;
  max-height: 100%;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}}

/* Full Image Slide - Image-focused slides with bold headers */
.image-slide {{
  background: var(--white);
  padding: 50px 60px;
}}

.image-slide .header {{
  border-bottom: 3px solid var(--primary);
  padding-bottom: 15px;
  margin-bottom: 30px;
}}

.image-slide h2 {{
  font-size: 36px;
  font-weight: 700;  /* Bold - 粗体 */
  color: var(--dark-gray);
  margin: 0;
  letter-spacing: -0.01em;
}}

.image-slide .image-full {{
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}}

.image-slide img {{
  max-width: 100%;
  max-height: 100%;
  border-radius: 8px;
}}

/* Typography utilities for emphasis */
.emphasis-heavy {{
  font-weight: 900;  /* Heavy/Black - 微软粗体 */
}}

.emphasis-bold {{
  font-weight: 700;  /* Bold - 粗体 */
}}

.emphasis-italic {{
  font-style: italic;  /* Italic - 斜体 */
}}

.text-accent {{
  color: var(--primary);
}}
"""

def generate_title_slide(slide: Dict[str, Any]) -> str:
    """Generate HTML for title slide"""
    subtitle = slide['content'][0] if slide['content'] else ''
    
    return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="slide title-slide">
    <h1>{slide['title']}</h1>
    {f'<p>{subtitle}</p>' if subtitle else ''}
  </div>
</body>
</html>"""

def generate_section_slide(slide: Dict[str, Any]) -> str:
    """Generate HTML for section slide"""
    subtitle = slide['content'][0] if slide['content'] else ''
    
    return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="slide section-slide">
    <h1>{slide['title']}</h1>
    {f'<p>{subtitle}</p>' if subtitle else ''}
  </div>
</body>
</html>"""

def generate_content_slide(slide: Dict[str, Any], image_path: str = None) -> str:
    """Generate HTML for content slide"""
    content_html = []
    
    for item in slide['content']:
        if isinstance(item, str):
            # Check if it looks like a list item or paragraph
            if len(item) < 100:
                content_html.append(f'<li>{item}</li>')
            else:
                content_html.append(f'<p>{item}</p>')
    
    # Wrap list items in ul
    content_str = ''.join(content_html)
    if '<li>' in content_str:
        items = [c for c in content_html if c.startswith('<li>')]
        paragraphs = [c for c in content_html if c.startswith('<p>')]
        content_str = '<ul>' + ''.join(items) + '</ul>' + ''.join(paragraphs)
    
    image_html = ''
    if image_path and slide.get('images'):
        img = slide['images'][0]
        if img['position'] == 'full':
            # Full image slide
            return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="slide image-slide">
    <div class="header">
      <h2>{slide['title']}</h2>
    </div>
    <div class="image-full">
      <img src="{image_path}" alt="slide image">
    </div>
  </div>
</body>
</html>"""
        else:
            # Side image
            image_html = f'''
    <div class="image-container">
      <img src="{image_path}" alt="slide image">
    </div>'''
    
    return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="slide content-slide">
    <div class="header">
      <h2>{slide['title']}</h2>
    </div>
    <div class="content">
      <div class="text-content">
        {content_str}
      </div>
      {image_html}
    </div>
  </div>
</body>
</html>"""

def generate_presentation(slides_json: str, output_dir: str):
    """Generate HTML slides from slides JSON"""
    
    # Load slides data
    with open(slides_json, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    slides = data['slides']
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate CSS
    css_path = output_path / 'styles.css'
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(get_css_template())
    
    print(f"✅ Generated styles.css")
    
    # Generate HTML slides
    html_files = []
    image_dir = Path(slides_json).parent / 'images'
    
    for i, slide in enumerate(slides):
        # Determine image path if slide has images
        image_path = None
        if slide.get('images'):
            potential_image = image_dir / f"slide_{i+1}_image_1.png"
            if potential_image.exists():
                image_path = str(potential_image)
        
        # Generate HTML based on slide type
        if slide['type'] == 'title':
            html = generate_title_slide(slide)
        elif slide['type'] == 'section':
            html = generate_section_slide(slide)
        else:
            html = generate_content_slide(slide, image_path)
        
        # Save HTML file
        html_file = output_path / f'slide_{i+1}.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        html_files.append(str(html_file))
        print(f"✅ Generated slide_{i+1}.html")
    
    # Generate conversion script
    generate_conversion_script(html_files, output_path)
    
    print(f"\n✅ Generated {len(html_files)} HTML slides in {output_dir}")
    print(f"\n📝 Next steps:")
    print(f"   1. Extract html2pptx: mkdir -p html2pptx && tar -xzf /mnt/skills/public/pptx/html2pptx.tgz -C html2pptx")
    print(f"   2. Run conversion: NODE_PATH=\"$(npm root -g)\" node {output_path}/convert.js")

def generate_conversion_script(html_files: List[str], output_path: Path):
    """Generate Node.js script to convert HTML to PPTX"""
    
    script = '''const pptxgen = require("pptxgenjs");
const { html2pptx } = require("./html2pptx");

async function main() {
  const pptx = new pptxgen();
  pptx.layout = "LAYOUT_16x9";
  pptx.author = "Tencent Cloud";
  pptx.company = "Tencent Cloud";
  pptx.subject = "Tencent Cloud Presentation";
  
  console.log("🚀 Converting HTML slides to PowerPoint...");
  
'''
    
    for html_file in html_files:
        rel_path = Path(html_file).name
        script += f'  await html2pptx("{rel_path}", pptx);\n'
        script += f'  console.log("✅ Added {rel_path}");\n'
    
    script += '''
  await pptx.writeFile("presentation.pptx");
  console.log("\\n✅ Presentation saved as presentation.pptx");
}

main().catch(console.error);
'''
    
    script_path = output_path / 'convert.js'
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(script)
    
    print(f"✅ Generated convert.js")

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_presentation.py <slides_json_file> [output_dir]")
        sys.exit(1)
    
    slides_json = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else './presentation'
    
    if not os.path.exists(slides_json):
        print(f"Error: File '{slides_json}' not found")
        sys.exit(1)
    
    generate_presentation(slides_json, output_dir)

if __name__ == '__main__':
    main()
