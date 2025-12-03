#!/usr/bin/env python3
"""
Image Generation Script
Generates images using text-to-image model (Banana or similar API)
"""

import json
import sys
import os
import base64
import requests
from pathlib import Path
from typing import Optional

class ImageGenerator:
    """Handles image generation using text-to-image models"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('BANANA_API_KEY', '')
        # Note: This is a template - actual API endpoints should be configured
        self.api_endpoint = os.getenv('IMAGE_API_ENDPOINT', 'https://api.example.com/generate')
    
    def generate_image(
        self,
        prompt: str,
        width: int = 1920,
        height: int = 1080,
        style: str = "professional",
        negative_prompt: str = "blurry, low quality, distorted, unprofessional"
    ) -> bytes:
        """
        Generate an image from text prompt
        
        Args:
            prompt: Text description of the image
            width: Image width in pixels
            height: Image height in pixels
            style: Style preset (professional, modern, tech, etc.)
            negative_prompt: Things to avoid in the image
        
        Returns:
            Image data as bytes
        """
        
        # Enhance prompt with style guidelines
        enhanced_prompt = self._enhance_prompt(prompt, style)
        
        print(f"🎨 Generating image: {width}x{height}")
        print(f"   Prompt: {enhanced_prompt[:80]}...")
        
        # For demonstration purposes, create a placeholder
        # In production, this would call the actual API
        if self.api_key and self._is_api_available():
            return self._call_api(enhanced_prompt, width, height, negative_prompt)
        else:
            return self._create_placeholder(width, height, prompt)
    
    def _enhance_prompt(self, prompt: str, style: str) -> str:
        """Enhance prompt with style-specific guidelines"""
        style_enhancers = {
            "professional": "professional photography, high quality, sharp focus, studio lighting",
            "modern": "modern design, clean aesthetics, minimalist, contemporary",
            "tech": "technology concept, futuristic, digital art, high-tech visualization",
            "business": "business environment, corporate setting, professional atmosphere"
        }
        
        enhancer = style_enhancers.get(style, style_enhancers["professional"])
        return f"{prompt}, {enhancer}"
    
    def _is_api_available(self) -> bool:
        """Check if API is configured and available"""
        # Simple check - in production, would ping the API
        return bool(self.api_key) and self.api_endpoint != 'https://api.example.com/generate'
    
    def _call_api(self, prompt: str, width: int, height: int, negative_prompt: str) -> bytes:
        """Call the actual image generation API"""
        try:
            payload = {
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "width": width,
                "height": height,
                "num_inference_steps": 30,
                "guidance_scale": 7.5
            }
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                self.api_endpoint,
                json=payload,
                headers=headers,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                # Assuming API returns base64 encoded image
                if 'image' in result:
                    return base64.b64decode(result['image'])
                elif 'images' in result and len(result['images']) > 0:
                    return base64.b64decode(result['images'][0])
            
            print(f"⚠️  API returned status {response.status_code}, using placeholder")
            return self._create_placeholder(width, height, prompt)
            
        except Exception as e:
            print(f"⚠️  Error calling API: {e}, using placeholder")
            return self._create_placeholder(width, height, prompt)
    
    def _create_placeholder(self, width: int, height: int, prompt: str) -> bytes:
        """Create a placeholder image when API is not available"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create gradient background
            img = Image.new('RGB', (width, height), color='#E0EBFF')
            draw = ImageDraw.Draw(img)
            
            # Add gradient effect
            for y in range(height):
                color_value = int(224 + (y / height) * 31)  # Gradient from #E0EBFF to #FFFFFF
                draw.rectangle([(0, y), (width, y+1)], fill=(color_value, color_value, 255))
            
            # Add Tencent Blue accent
            accent_height = height // 4
            draw.rectangle([(0, 0), (width, accent_height)], fill='#006EFF')
            
            # Add text
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
                small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
            except:
                font = ImageFont.load_default()
                small_font = ImageFont.load_default()
            
            # Title
            title = "Tencent Cloud"
            title_bbox = draw.textbbox((0, 0), title, font=font)
            title_width = title_bbox[2] - title_bbox[0]
            draw.text(((width - title_width) // 2, accent_height // 3), title, fill='white', font=font)
            
            # Subtitle
            subtitle = prompt[:60] + "..." if len(prompt) > 60 else prompt
            subtitle_bbox = draw.textbbox((0, 0), subtitle, font=small_font)
            subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
            draw.text(((width - subtitle_width) // 2, height // 2), subtitle, fill='#1F2329', font=small_font)
            
            # Save to bytes
            from io import BytesIO
            buffer = BytesIO()
            img.save(buffer, format='PNG')
            return buffer.getvalue()
            
        except ImportError:
            # If PIL is not available, return minimal placeholder
            print("⚠️  PIL not available, creating minimal placeholder")
            return b''
    
    def save_image(self, image_data: bytes, output_path: str) -> bool:
        """Save image data to file"""
        try:
            with open(output_path, 'wb') as f:
                f.write(image_data)
            print(f"✅ Image saved: {output_path}")
            return True
        except Exception as e:
            print(f"❌ Error saving image: {e}")
            return False

def parse_size(size_str: str) -> tuple:
    """Parse size string like '1920x1080' into (width, height)"""
    parts = size_str.lower().replace('x', ' ').split()
    if len(parts) >= 2:
        return int(parts[0]), int(parts[1])
    return 1920, 1080

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_image.py <slides_json_file>")
        print("   or: python generate_image.py --single <prompt> <size> <output>")
        sys.exit(1)
    
    if sys.argv[1] == '--single':
        # Single image generation
        if len(sys.argv) < 5:
            print("Usage: python generate_image.py --single <prompt> <size> <output>")
            sys.exit(1)
        
        prompt = sys.argv[2]
        size = sys.argv[3]
        output = sys.argv[4]
        
        width, height = parse_size(size)
        
        generator = ImageGenerator()
        image_data = generator.generate_image(prompt, width, height)
        generator.save_image(image_data, output)
        
    else:
        # Batch generation from slides JSON
        slides_file = sys.argv[1]
        
        try:
            with open(slides_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"Error: File '{slides_file}' not found")
            sys.exit(1)
        
        generator = ImageGenerator()
        output_dir = Path(slides_file).parent / 'images'
        output_dir.mkdir(exist_ok=True)
        
        image_count = 0
        for i, slide in enumerate(data['slides']):
            for j, img in enumerate(slide.get('images', [])):
                width, height = parse_size(img['size'])
                prompt = f"{img['prompt']}. {img['requirements']}"
                
                output_path = output_dir / f"slide_{i+1}_image_{j+1}.png"
                
                image_data = generator.generate_image(prompt, width, height)
                if generator.save_image(image_data, str(output_path)):
                    image_count += 1
        
        print(f"\n✅ Generated {image_count} images in {output_dir}")

if __name__ == '__main__':
    main()
