#coding:utf-8

# 图片及视频检测结果保存路径
save_path = 'save_data'

# 使用的模型路径
model_path = 'models/best.pt'

names = {
0: 'Bad Welding',1: 'Crack',2: 'Excess Reinforcement', 3:'Good Welding', 4:'Porosity', 5:'Spatters'
}

CH_names =  [ "焊接不良","裂纹","钢筋过多","焊接良好","气孔","飞溅"]
