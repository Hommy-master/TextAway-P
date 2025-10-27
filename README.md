# TextAway-P
一键去掉图片中的文字

## 功能
自动检测并去除图片中的文字，生成干净的图片。

## 安装依赖

使用uv工具安装（推荐）：
```bash
uv sync
```

或者使用传统pip安装：
```bash
pip install opencv-python Pillow numpy
```

## 使用方法

使用uv运行：
```bash
uv run main.py --input input.jpg --output output.jpg
```

或者直接运行（需要先安装依赖）：
```bash
python main.py --input input.jpg --output output.jpg
```

## 参数说明
- `--input`: 输入图片路径（必需）
- `--output`: 输出图片路径（必需）

## 示例
```bash
uv run main.py --input test_image.jpg --output clean_image.jpg
```

## 技术说明
- 使用OpenCV进行文字检测和修复
- 通过形态学操作和图像修复算法去除图片中的文字