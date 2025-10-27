#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TextAway-P: 一键去除图片中的文字
"""

import argparse
import os
import sys
from PIL import Image
import cv2
import numpy as np


def remove_text_from_image(input_path, output_path):
    """
    从图片中去除文字
    
    Args:
        input_path (str): 输入图片路径
        output_path (str): 输出图片路径
    """
    # 检查输入文件是否存在
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"输入文件不存在: {input_path}")
    
    # 读取图片
    image = cv2.imread(input_path)
    if image is None:
        raise ValueError(f"无法读取图片: {input_path}")
    
    # 转换为灰度图
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # 使用形态学操作检测文字区域
    # 创建结构元素
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (20, 1))
    
    # 形态学梯度
    gradient = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, kernel)
    
    # 二值化
    _, binary = cv2.threshold(gradient, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    
    # 膨胀和腐蚀操作以连接文本区域
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
    
    # 查找轮廓
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 创建掩码
    mask = np.zeros_like(gray)
    
    # 在掩码上绘制轮廓
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        # 过滤掉太小或太大的区域
        if 50 < w * h < image.shape[0] * image.shape[1] * 0.8:
            cv2.rectangle(mask, (x, y), (x + w, y + h), 255, -1)
    
    # 应用修复算法
    mask = cv2.dilate(mask, kernel, iterations=2)
    result = cv2.inpaint(image, mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
    
    # 保存结果
    cv2.imwrite(output_path, result)
    print(f"处理完成，结果已保存到: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='TextAway-P: 去除图片中的文字')
    parser.add_argument('--input', required=True, help='输入图片路径')
    parser.add_argument('--output', required=True, help='输出图片路径')
    
    args = parser.parse_args()
    
    input_path = args.input
    output_path = args.output
    
    try:
        remove_text_from_image(input_path, output_path)
    except Exception as e:
        print(f"处理失败: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()