# 阿里妈妈字体系统使用指南
# Alimama Font System Guide

## 🎨 字体配置 / Font Configuration

### 主要字体 / Primary Fonts

**中文 / Chinese:**
- **Alimama ShuHeiTi** (阿里妈妈数黑体) - 主字体
- Microsoft YaHei (微软雅黑) - 备用字体

**英文 / English:**
- Inter
- Segoe UI
- Helvetica
- Arial

## 📊 字体权重与用途 / Font Weights & Usage

### 1. Heavy/Black (900) - 微软粗体
**用途：**
- 主标题幻灯片的大标题
- 章节分隔幻灯片的标题
- 需要极强视觉冲击力的文字

**示例：**
```css
font-weight: 900;
```

**应用场景：**
- Title Slide H1: 56px, weight 900
- Section Slide H1: 48px, weight 900

### 2. Bold (700) - 粗体
**用途：**
- 内容幻灯片的标题
- 重要信息强调
- 列表中的关键词

**示例：**
```css
font-weight: 700;
```

**应用场景：**
- Content Slide H2: 36px, weight 700
- Strong emphasis: `<strong>` or `<b>` tags
- Key points in bullet lists

### 3. Medium (500) - 中等
**用途：**
- 次要强调
- 小标题

**示例：**
```css
font-weight: 500;
```

### 4. Regular (400) - 常规
**用途：**
- 正文内容
- 描述性文字
- 列表项

**示例：**
```css
font-weight: 400;
```

**应用场景：**
- Body text: 18px
- Bullet points: 20px
- General content

### 5. Italic - 斜体
**用途：**
- 副标题
- 引用
- 细节说明
- 柔和的强调

**示例：**
```css
font-style: italic;
```

**应用场景：**
- Title slide subtitle
- Section slide description
- Quotes and citations
- Subtle emphasis within text

## 🎯 字体层次体系 / Font Hierarchy

### 视觉权重从高到低：
1. **Heavy (900)** - 最强视觉冲击 / Strongest Impact
2. **Bold (700)** - 强调标题 / Emphasized Headers
3. **Medium (500)** - 次要强调 / Secondary Emphasis
4. **Regular (400)** - 正文内容 / Body Content
5. **Italic** - 细节补充 / Subtle Details

## 💡 使用建议 / Usage Guidelines

### DO ✅

1. **主标题使用 Heavy (900)**
   ```html
   <h1 style="font-weight: 900;">腾讯云智能计算解决方案</h1>
   ```

2. **内容标题使用 Bold (700)**
   ```html
   <h2 style="font-weight: 700;">核心技术优势</h2>
   ```

3. **副标题使用 Italic**
   ```html
   <p style="font-style: italic;">企业级云计算平台 | 助力数字化转型</p>
   ```

4. **正文使用 Regular (400)**
   ```html
   <p style="font-weight: 400;">服务全球数百万企业客户</p>
   ```

5. **强调使用 Bold**
   ```html
   <li>全球化部署：在全球<strong>25个地理区域</strong>部署了60多个可用区</li>
   ```

### DON'T ❌

1. ❌ 不要在正文中过度使用 Heavy (900)
2. ❌ 不要混用多种强调方式（同时使用 Bold + Italic + Color）
3. ❌ 不要在小字号中使用 Heavy weight (难以阅读)
4. ❌ 不要忽略字体层次，所有文字都使用相同权重

## 🎨 配色与字体组合 / Color & Font Combinations

### 1. 白底黑字 + 粗体
```css
background: #FFFFFF;
color: #1F2329;  /* Dark Gray */
font-weight: 700;  /* Bold */
```

### 2. 蓝底白字 + Heavy
```css
background: linear-gradient(135deg, #006EFF, #0052D9);
color: #FFFFFF;
font-weight: 900;  /* Heavy */
```

### 3. 浅蓝底深灰字 + 斜体
```css
background: #E0EBFF;  /* Light Blue */
color: #4E5969;  /* Medium Gray */
font-style: italic;
```

## 📱 响应式字体大小 / Responsive Font Sizes

### 16:9 幻灯片 (960×540px)

```css
/* Title Slide */
h1: 56px, weight 900, line-height 1.2
p:  24px, weight 400, italic, line-height 1.6

/* Section Slide */
h1: 48px, weight 900, line-height 1.2
p:  20px, weight 400, italic, line-height 1.6

/* Content Slide */
h2: 36px, weight 700, line-height 1.3
li: 20px, weight 400, line-height 1.5
p:  18px, weight 400, line-height 1.6
```

## 🔧 实现细节 / Implementation Details

### CSS Font Stack
```css
font-family: 'Alimama ShuHeiTi', 'Microsoft YaHei', -apple-system, 'Segoe UI', 'Inter', sans-serif;
```

### 字体回退机制 / Font Fallback
1. 优先使用 Alimama ShuHeiTi (如果系统已安装)
2. 回退到 Microsoft YaHei (Windows常见)
3. 回退到系统默认无衬线字体

### 字体加载声明 / Font Face Declarations
```css
@font-face {
  font-family: 'Alimama ShuHeiTi';
  font-weight: 400;  /* Regular */
}

@font-face {
  font-family: 'Alimama ShuHeiTi';
  font-weight: 700;  /* Bold */
}

@font-face {
  font-family: 'Alimama ShuHeiTi';
  font-weight: 900;  /* Heavy/Black */
}
```

## 📖 示例对比 / Before & After Examples

### 之前 (PingFang SC)
```css
font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
h1 { font-weight: 700; }  /* 仅使用粗体 */
```

### 之后 (Alimama ShuHeiTi)
```css
font-family: 'Alimama ShuHeiTi', 'Microsoft YaHei', sans-serif;
h1 { font-weight: 900; }  /* Heavy - 微软粗体，更强冲击力 */
h2 { font-weight: 700; }  /* Bold - 粗体 */
p.subtitle { font-style: italic; }  /* 斜体用于副标题 */
```

## 🎯 快速参考 / Quick Reference

| 元素 | 字号 | 字重 | 样式 | 用途 |
|------|------|------|------|------|
| Title H1 | 56px | 900 | - | 主标题(微软粗体) |
| Section H1 | 48px | 900 | - | 章节标题(微软粗体) |
| Content H2 | 36px | 700 | - | 内容标题(粗体) |
| Subtitle | 24px | 400 | italic | 副标题(斜体) |
| Body | 18-20px | 400 | - | 正文 |
| Emphasis | - | 700 | - | 强调(粗体) |

## ✨ 最佳实践 / Best Practices

1. **建立清晰的视觉层次**
   - Level 1: Heavy (900) - 主要标题
   - Level 2: Bold (700) - 次要标题
   - Level 3: Regular (400) - 正文

2. **适当使用斜体**
   - 用于副标题和说明
   - 不要过度使用
   - 避免在大段文字中使用

3. **保持一致性**
   - 同类元素使用相同字体样式
   - 建立标准模板
   - 遵循品牌指南

4. **测试可读性**
   - 确保在不同设备上清晰可读
   - 注意对比度
   - 测试不同字号

---

**更新日期：** 2024
**适用范围：** 腾讯云演示文稿
**字体版本：** Alimama ShuHeiTi, Microsoft YaHei
