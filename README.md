# 焊接质量检测系统

基于 YOLOv8 的焊接质量检测系统，使用 PyQt5 构建图形用户界面。

## 功能特点

- **图片检测**：支持单张图片的焊接缺陷检测
- **视频检测**：支持视频文件的实时检测
- **摄像头检测**：支持摄像头实时流检测
- **批量检测**：支持文件夹批量图片检测
- **结果保存**：支持保存检测结果图片和视频

## 检测类别

| 类别编号 | 英文名称 | 中文名称 |
| :--- | :--- | :--- |
| 0 | Bad Welding | 焊接不良 |
| 1 | Crack | 裂纹 |
| 2 | Excess Reinforcement | 钢筋过多 |
| 3 | Good Welding | 焊接良好 |
| 4 | Porosity | 气孔 |
| 5 | Spatters | 飞溅 |

## 技术栈

- **框架**: PyQt5
- **模型**: YOLOv8 (Ultralytics)
- **深度学习**: PyTorch
- **图像处理**: OpenCV

## 安装与运行

### 环境要求

- Python 3.9+
- CUDA 11.1+ (可选，用于 GPU 加速)

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行程序

```bash
python MainProgram.py
```

## 项目结构

```
PartDetectionPython/
├── MainProgram.py       # 主程序入口
├── Config.py            # 配置文件
├── detect_tools.py      # 检测工具函数
├── login_widget.py      # 登录界面组件
├── requirements.txt     # 依赖列表
├── models/              # 模型文件目录
│   └── best.pt          # YOLOv8 模型权重
├── UIProgram/           # UI 组件目录
│   ├── UiMain.py        # 主界面 UI
│   ├── QssLoader.py     # QSS 样式加载器
│   ├── precess_bar.py   # 进度条组件
│   └── style.css        # 样式文件
├── Font/                # 字体文件
├── datasets/            # 数据集
└── save_data/           # 检测结果保存目录
```

## 使用说明

1. 启动程序后，点击「打开图片」按钮选择要检测的图片
2. 系统会自动检测图片中的焊接缺陷并标记
3. 可以调整置信度阈值和 IOU 阈值
4. 检测结果会显示在表格中，包括目标类别、置信度和位置信息

## 许可证

MIT License
