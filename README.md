# 189-xbk
# 电信星播客验证码识别模型接口（原创脚本，仅供学习交流使用，关注忒星不迷路）
## 基于ddddocr-trainer训练 训练数据集1.6w+ 识别准确率99.9%
## 验证码预览：<https://xbk.189.cn/xbkapi/api/auth/captcha?guid=111>
# 运行效果
![image](a3d767f330.png)
# 说明
1.安装Python3.10+

2.安装模块命令（cmd执行）

```text
pip install ddddocr flask flask_cors -i https://pypi.doubanio.com/simple/
```

3.运行命令
```text
python main.py
```
4.使用
```text
表单请求
post http://127.0.0.1:1120/nomalImg
img: 图片文件内容base64 如data:image/png;base64,FWAE4FSD7FG7A5FWAF==
type: "189"
返回结果如：18+21=
```

# 加作者微信：g4994g 拉你加入忒星科技活动开源交流群：
![image](cf802a18a8c.png)