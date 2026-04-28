try:
    import lxml
    print(f"lxml version: {lxml.__version__}")
    
    # 尝试导入具体的 cext 模块，看是否报错
    from lxml import etree
    print("lxml.etree imported successfully!")
    
    import cv2
    print(f"OpenCV version: {cv2.__version__}")
    
    # 如果是 ultralytics
    from ultralytics import YOLO
    print("Ultralytics YOLO imported successfully!")
    
    print("\n 环境检查通过，可以开始训练了！")
    
except ImportError as e:
    print(f"\n 仍然报错: {e}")