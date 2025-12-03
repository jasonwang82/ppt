#!/usr/bin/env python3
"""
Markdown to Slide Structure Parser
Intelligently parses markdown content and structures it into presentation slides.
"""

import re
import json
import sys
from typing import List, Dict, Any
from dataclasses import dataclass, asdict

@dataclass
class ImagePlaceholder:
    """Represents an image placeholder in a slide"""
    size: str  # e.g., "960x540", "600x400"
    prompt: str
    requirements: str
    position: str  # e.g., "full", "right", "center"

@dataclass
class Slide:
    """Represents a single slide"""
    type: str  # title, section, content, image, data
    title: str
    content: List[str]
    notes: str
    images: List[ImagePlaceholder]

class MarkdownSlideParser:
    def __init__(self, markdown_text: str):
        self.markdown = markdown_text
        self.slides: List[Slide] = []
        
    def parse(self) -> List[Slide]:
        """Main parsing method"""
        # Split by level 1 and 2 headers
        sections = self._split_by_headers()
        
        # Process each section
        for i, section in enumerate(sections):
            if i == 0 and section['level'] == 1:
                # First h1 becomes title slide
                self._create_title_slide(section)
            elif section['level'] == 1:
                # Other h1s become section dividers
                self._create_section_slide(section)
            else:
                # h2 and content become content slides
                self._create_content_slides(section)
        
        return self.slides
    
    def _split_by_headers(self) -> List[Dict[str, Any]]:
        """Split markdown by headers"""
        sections = []
        lines = self.markdown.split('\n')
        current_section = None
        
        for line in lines:
            # Check for headers
            h1_match = re.match(r'^#\s+(.+)$', line)
            h2_match = re.match(r'^##\s+(.+)$', line)
            
            if h1_match:
                if current_section:
                    sections.append(current_section)
                current_section = {
                    'level': 1,
                    'title': h1_match.group(1).strip(),
                    'content': []
                }
            elif h2_match:
                if current_section:
                    sections.append(current_section)
                current_section = {
                    'level': 2,
                    'title': h2_match.group(1).strip(),
                    'content': []
                }
            else:
                if current_section:
                    current_section['content'].append(line)
        
        if current_section:
            sections.append(current_section)
        
        return sections
    
    def _create_title_slide(self, section: Dict[str, Any]):
        """Create title slide"""
        subtitle_lines = [line.strip() for line in section['content'] if line.strip()]
        subtitle = '\n'.join(subtitle_lines[:3]) if subtitle_lines else ''
        
        self.slides.append(Slide(
            type='title',
            title=section['title'],
            content=[subtitle] if subtitle else [],
            notes='',
            images=[]
        ))
    
    def _create_section_slide(self, section: Dict[str, Any]):
        """Create section divider slide"""
        subtitle_lines = [line.strip() for line in section['content'] if line.strip()]
        subtitle = '\n'.join(subtitle_lines[:2]) if subtitle_lines else ''
        
        self.slides.append(Slide(
            type='section',
            title=section['title'],
            content=[subtitle] if subtitle else [],
            notes='',
            images=[]
        ))
    
    def _create_content_slides(self, section: Dict[str, Any]):
        """Create content slides from section"""
        title = section['title']
        content_text = '\n'.join(section['content'])
        
        # Parse content into structured elements
        elements = self._parse_content_elements(content_text)
        
        # Determine if we need to split into multiple slides
        if self._should_split_content(elements):
            # Split into multiple slides
            chunks = self._chunk_content(elements)
            for i, chunk in enumerate(chunks):
                slide_title = title if i == 0 else f"{title} (续)"
                self._add_content_slide(slide_title, chunk)
        else:
            # Single slide
            self._add_content_slide(title, elements)
    
    def _parse_content_elements(self, content: str) -> List[Dict[str, Any]]:
        """Parse content into structured elements"""
        elements = []
        lines = content.split('\n')
        current_list = []
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_list:
                    elements.append({'type': 'list', 'items': current_list})
                    current_list = []
                continue
            
            # Check for list items
            if re.match(r'^[-*+]\s+', line):
                item = re.sub(r'^[-*+]\s+', '', line)
                current_list.append(item)
            elif re.match(r'^\d+\.\s+', line):
                item = re.sub(r'^\d+\.\s+', '', line)
                current_list.append(item)
            else:
                if current_list:
                    elements.append({'type': 'list', 'items': current_list})
                    current_list = []
                if line:
                    elements.append({'type': 'text', 'content': line})
        
        if current_list:
            elements.append({'type': 'list', 'items': current_list})
        
        return elements
    
    def _should_split_content(self, elements: List[Dict[str, Any]]) -> bool:
        """Determine if content should be split into multiple slides"""
        # Count total items
        total_items = sum(len(e['items']) if e['type'] == 'list' else 1 for e in elements)
        
        # Split if more than 6 items or 3 paragraphs
        return total_items > 6
    
    def _chunk_content(self, elements: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Chunk content into multiple slides"""
        chunks = []
        current_chunk = []
        current_count = 0
        
        for element in elements:
            element_count = len(element['items']) if element['type'] == 'list' else 1
            
            if current_count + element_count > 5 and current_chunk:
                chunks.append(current_chunk)
                current_chunk = [element]
                current_count = element_count
            else:
                current_chunk.append(element)
                current_count += element_count
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks
    
    def _add_content_slide(self, title: str, elements: List[Dict[str, Any]]):
        """Add a content slide"""
        content = []
        for element in elements:
            if element['type'] == 'list':
                content.extend(element['items'])
            else:
                content.append(element['content'])
        
        # Determine if image is needed
        images = []
        if self._should_add_image(title, content):
            images.append(self._generate_image_placeholder(title, content))
        
        self.slides.append(Slide(
            type='content',
            title=title,
            content=content,
            notes='',
            images=images
        ))
    
    def _should_add_image(self, title: str, content: List[str]) -> bool:
        """Determine if slide should have an image"""
        # Keywords that suggest visual content
        visual_keywords = [
            '架构', '系统', '流程', '技术', '方案', '平台', '网络', '云',
            'architecture', 'system', 'flow', 'technology', 'solution', 'platform', 'network', 'cloud',
            '产品', '功能', '服务', '优势', '特点',
            'product', 'feature', 'service', 'advantage', 'benefit'
        ]
        
        text = title + ' ' + ' '.join(content)
        text_lower = text.lower()
        
        return any(keyword in text_lower for keyword in visual_keywords)
    
    def _generate_image_placeholder(self, title: str, content: List[str]) -> ImagePlaceholder:
        """Generate image placeholder with prompt"""
        # Analyze content to create prompt
        text = title + ' ' + ' '.join(content[:3])
        
        # Determine image position and size based on content length
        content_length = sum(len(c) for c in content)
        
        if content_length < 150:
            size = "960x540"
            position = "full"
        elif content_length < 300:
            size = "600x400"
            position = "right"
        else:
            size = "400x300"
            position = "right"
        
        # Generate prompt
        prompt = self._create_image_prompt(title, text)
        
        return ImagePlaceholder(
            size=size,
            prompt=prompt,
            requirements="Professional, clean, modern tech aesthetic with Tencent Blue (#006EFF) accents, high detail, sharp focus",
            position=position
        )
    
    def _create_image_prompt(self, title: str, context: str) -> str:
        """Create AI image generation prompt"""
        # Simplified prompt generation
        if any(word in context.lower() for word in ['云', 'cloud', '服务器', 'server']):
            return f"Modern cloud computing infrastructure, servers in data center, technology background, professional lighting, Tencent Blue accents, high-tech atmosphere"
        elif any(word in context.lower() for word in ['网络', 'network', '连接', 'connect']):
            return f"Global network connectivity visualization, digital connections, world map with network nodes, modern tech style, blue lighting"
        elif any(word in context.lower() for word in ['数据', 'data', '分析', 'analytics']):
            return f"Data analytics visualization, dashboard interface, charts and graphs, modern business intelligence, clean design"
        elif any(word in context.lower() for word in ['安全', 'security', '保护', 'protect']):
            return f"Cybersecurity shield, digital protection, secure network, modern security technology, professional atmosphere"
        else:
            return f"Modern technology and innovation concept, abstract tech background, clean professional design, Tencent Blue color scheme"

def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_markdown.py <markdown_file>")
        sys.exit(1)
    
    markdown_file = sys.argv[1]
    
    try:
        with open(markdown_file, 'r', encoding='utf-8') as f:
            markdown_text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{markdown_file}' not found")
        sys.exit(1)
    
    parser = MarkdownSlideParser(markdown_text)
    slides = parser.parse()
    
    # Convert to JSON
    output = {
        'total_slides': len(slides),
        'slides': [asdict(slide) for slide in slides]
    }
    
    # Output JSON
    output_file = markdown_file.replace('.md', '_slides.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Parsed {len(slides)} slides")
    print(f"✅ Output saved to: {output_file}")
    
    # Summary
    type_counts = {}
    image_count = 0
    for slide in slides:
        type_counts[slide.type] = type_counts.get(slide.type, 0) + 1
        image_count += len(slide.images)
    
    print(f"\n📊 Slide Type Summary:")
    for slide_type, count in type_counts.items():
        print(f"   - {slide_type}: {count}")
    print(f"   - Total images: {image_count}")

if __name__ == '__main__':
    main()
