from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from math import cos, sin, radians
from pathlib import Path

OUT = Path(r"D:\codex\projects\beginner-robot-arm\outputs\beginner_robot_arm_drawing_package_2026-07-28.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)
W, H = landscape(A4)

FONT = "Helvetica"
FONT_B = "Helvetica-Bold"
try:
    pdfmetrics.registerFont(TTFont("NotoSansCJK", r"C:\Windows\Fonts\msyh.ttc"))
    FONT = FONT_B = "NotoSansCJK"
except Exception:
    pass

def txt(c, s, x, y, size=8, bold=False, color=colors.black):
    c.setFont(FONT_B if bold else FONT, size); c.setFillColor(color); c.drawString(x, y, s)

def title(c, name, subtitle, page):
    c.setFillColor(colors.HexColor('#17365D')); c.rect(0, H-18*mm, W, 18*mm, fill=1, stroke=0)
    txt(c, name, 12*mm, H-11*mm, 17, True, colors.white)
    txt(c, subtitle, 12*mm, H-16*mm, 7, False, colors.white)
    c.setStrokeColor(colors.HexColor('#17365D')); c.rect(8*mm, 8*mm, W-16*mm, H-28*mm, fill=0)
    txt(c, '单位：mm    比例：NTS（按标注尺寸建模）    版本：教学版 v1.0', 11*mm, 11*mm, 7)
    txt(c, f'页 {page} / 5', W-28*mm, 11*mm, 7)

def dim_h(c, x1, x2, y, label, obj_y=None):
    c.setStrokeColor(colors.HexColor('#4472C4')); c.setFillColor(colors.HexColor('#4472C4')); c.setLineWidth(.55)
    c.line(x1,y,x2,y); c.line(x1,y-2.5,x1,y+2.5); c.line(x2,y-2.5,x2,y+2.5)
    if obj_y is not None:
        c.setDash(2,1); c.line(x1,obj_y,x1,y); c.line(x2,obj_y,x2,y); c.setDash()
    c.setFont(FONT,7); c.drawCentredString((x1+x2)/2,y+3,label)

def dim_v(c, x, y1, y2, label, obj_x=None):
    c.setStrokeColor(colors.HexColor('#4472C4')); c.setFillColor(colors.HexColor('#4472C4')); c.line(x,y1,x,y2); c.line(x-2.5,y1,x+2.5,y1); c.line(x-2.5,y2,x+2.5,y2)
    if obj_x is not None:
        c.setDash(2,1); c.line(obj_x,y1,x,y1); c.line(obj_x,y2,x,y2); c.setDash()
    c.saveState(); c.translate(x+3,(y1+y2)/2); c.rotate(90); c.setFont(FONT,7); c.drawCentredString(0,0,label); c.restoreState()

def hole(c,x,y,d,label=None):
    c.setStrokeColor(colors.black); c.circle(x,y,d/2,stroke=1,fill=0); c.line(x-d/2-3,y,x+d/2+3,y); c.line(x,y-d/2-3,x,y+d/2+3)
    if label: txt(c,label,x+d/2+3,y+2,7)

def note(c, x, y, lines):
    c.setFillColor(colors.HexColor('#EAF1FB')); c.setStrokeColor(colors.HexColor('#4472C4')); c.roundRect(x,y-len(lines)*12-10,155,len(lines)*12+18,4,fill=1,stroke=1)
    for i,line in enumerate(lines): txt(c,line,x+6,y-14-i*12,7)

def page1(c):
    title(c,'简易机器人手臂 - 总装配图','SolidWorks 新手练习：草图、拉伸、旋转、阵列、配合',1)
    # base, tower and links
    bx,by=62*mm,48*mm
    c.setFillColor(colors.HexColor('#D9E2F3')); c.setStrokeColor(colors.black)
    c.ellipse(bx-38,by-14,bx+38,by+14,fill=1); c.rect(bx-38,by-14,76,8,fill=1)
    c.setFillColor(colors.HexColor('#B4C7E7')); c.rect(bx-18,by-6,36,57,fill=1); c.rect(bx-24,by+48,48,7,fill=1)
    # pivots and members
    hole(c,bx,by+46,10,'肩关节 Ø10')
    c.setFillColor(colors.HexColor('#FFE699')); c.setStrokeColor(colors.black)
    c.saveState(); c.translate(bx,by+46); c.rotate(-28); c.roundRect(0,-9,106,18,5,fill=1); c.restoreState()
    ex,ey=bx+94,by-4; hole(c,ex,ey,10,'肘关节 Ø10')
    c.saveState(); c.translate(ex,ey); c.rotate(35); c.roundRect(0,-8,92,16,5,fill=1); c.restoreState()
    wx,wy=ex+76,ey+53; hole(c,wx,wy,10,'腕关节 Ø10')
    c.setFillColor(colors.HexColor('#C6E0B4')); c.roundRect(wx+1,wy-12,38,24,4,fill=1)
    # gripper
    c.line(wx+39,wy+8,wx+62,wy+20); c.line(wx+39,wy-8,wx+62,wy-20); c.setLineWidth(4); c.line(wx+62,wy+20,wx+72,wy+20); c.line(wx+62,wy-20,wx+72,wy-20); c.setLineWidth(1)
    # leaders
    for label, x1,y1,x2,y2 in [('P01 基座',bx-35,by-2,25*mm,84*mm),('P02 立柱',bx-15,by+25,25*mm,105*mm),('P03 上臂',bx+40,by+25,110*mm,128*mm),('P04 前臂',ex+45,ey+22,176*mm,74*mm),('P05 掌座',wx+22,wy,205*mm,130*mm),('P06 手指 x2',wx+60,wy+20,225*mm,150*mm)]:
        c.setStrokeColor(colors.HexColor('#7F7F7F')); c.line(x1,y1,x2,y2); txt(c,label,x2+2,y2-2,8,True)
    note(c,220*mm,104*mm,['建议装配顺序：基座 → 立柱 → 上臂 → 前臂 → 掌座 → 手指。','所有转动副使用同轴 + 重合（或距离）配合。','默认材料：PLA，所有孔可按打印机调整为 Ø10.2。'])
    note(c,220*mm,58*mm,['推荐学习目标：','1. P01 旋转特征；P02/P03/P04 拉伸；P05/P06 拉伸切除。','2. 圆周阵列、镜像、倒角/圆角、智能尺寸。','3. 装配中的同心、重合、限位角度配合。'])
    txt(c,'BOM（非标准件）',20*mm,43*mm,9,True)
    rows=[('M10 x 70 螺栓','3'),('M10 垫圈','6'),('M10 尼龙锁紧螺母','3'),('M4 x 16 螺钉（立柱）','4')]
    for i,(a,b) in enumerate(rows): txt(c,a,20*mm,36*mm-i*5*mm,7); txt(c,b,85*mm,36*mm-i*5*mm,7)

def page2(c):
    title(c,'零件图 1 - 基座与立柱','P01、P02：从最基本的草图和拉伸开始',2)
    # base view
    ox,oy=62*mm,104*mm
    c.setFillColor(colors.HexColor('#D9E2F3')); c.circle(ox,oy,45,fill=1); c.setFillColor(colors.white); c.circle(ox,oy,10,fill=1)
    for ang in [45,135,225,315]: hole(c,ox+33*cos(radians(ang)),oy+33*sin(radians(ang)),4)
    dim_h(c,ox-45,ox+45,oy-57,'Ø90',oy-45); txt(c,'P01 基座（1 件）',20*mm,150*mm,10,True); txt(c,'厚 8；中心孔 Ø20；4 x Ø4 通孔，PCD Ø66',20*mm,143*mm,7)
    # side base
    c.setFillColor(colors.HexColor('#D9E2F3')); c.rect(ox-45,55*mm,90,8,fill=1); dim_h(c,ox-45,ox+45,51*mm,'90',55*mm); dim_v(c,ox+56,55*mm,63*mm,'8',ox+45)
    # tower
    tx,ty=165*mm,101*mm
    c.setFillColor(colors.HexColor('#B4C7E7')); c.roundRect(tx,ty,38,65,3,fill=1); hole(c,tx+19,ty+51,10); hole(c,tx+19,ty+14,4)
    dim_h(c,tx,tx+38,ty-10,'38',ty); dim_v(c,tx+49,ty,ty+65,'65',tx+38)
    txt(c,'P02 立柱（1 件）',145*mm,150*mm,10,True); txt(c,'厚 18；肩轴孔 Ø10；孔中心距底部 51；底孔 Ø4',145*mm,143*mm,7)
    # top view thickness
    c.setFillColor(colors.HexColor('#B4C7E7')); c.rect(tx,55*mm,38,18,fill=1); dim_h(c,tx,tx+38,51*mm,'38',55*mm); dim_v(c,tx+47,55*mm,73*mm,'18',tx+38)
    note(c,22*mm,42*mm,['P01 建模：前视基准面画 Ø90/Ø20，拉伸 8；在顶面建 1 个 Ø4 孔，圆周阵列 4。','P02 建模：前视轮廓拉伸 18；用孔向导或拉伸切除完成 Ø10、Ø4 孔。','倒角可最后添加：外边缘 C1（可选）。'])

def link(c, x,y,L,Wd,hole_d,name,desc):
    c.setFillColor(colors.HexColor('#FFE699')); c.setStrokeColor(colors.black); c.roundRect(x,y-Wd/2,L,Wd, Wd/2,fill=1)
    hole(c,x+Wd/2,y,hole_d); hole(c,x+L-Wd/2,y,hole_d)
    dim_h(c,x,x+L,y-Wd/2-13,str(int(L)),y-Wd/2); dim_h(c,x+Wd/2,x+L-Wd/2,y+Wd/2+9,str(int(L-Wd)),y+Wd/2)
    dim_v(c,x+L+12,y-Wd/2,y+Wd/2,str(int(Wd)),x+L)
    txt(c,name,x,y+Wd/2+23,10,True); txt(c,desc,x,y+Wd/2+15,7)

def page3(c):
    title(c,'零件图 2 - 上臂与前臂','P03、P04：掌握双孔连杆、对称草图与圆角',3)
    link(c,25*mm,118*mm,135,28,10,'P03 上臂（1 件）','厚 14；两孔 Ø10；孔中心距 107；端部 R14')
    link(c,25*mm,63*mm,115,24,10,'P04 前臂（1 件）','厚 12；两孔 Ø10；孔中心距 91；端部 R12')
    # section / thicknesses
    c.setFillColor(colors.HexColor('#FFF2CC')); c.rect(185*mm,111*mm,28,14,fill=1); dim_h(c,185*mm,213*mm,104*mm,'28',111*mm); dim_v(c,220*mm,111*mm,125*mm,'14',213*mm); txt(c,'P03 截面',185*mm,135*mm,8,True)
    c.setFillColor(colors.HexColor('#FFF2CC')); c.rect(185*mm,58*mm,24,12,fill=1); dim_h(c,185*mm,209*mm,51*mm,'24',58*mm); dim_v(c,216*mm,58*mm,70*mm,'12',209*mm); txt(c,'P04 截面',185*mm,80*mm,8,True)
    note(c,25*mm,39*mm,['建模提示：在前视基准面用中心矩形 + 两个端部圆组成外形。','使用“转换实体引用”或智能尺寸保证两孔在同一中心线上。','先做一端孔，再镜像特征；最后对外边缘添加 R2 圆角（可选）。'])

def page4(c):
    title(c,'零件图 3 - 掌座与夹爪','P05、P06：拉伸切除、镜像、装配配合练习',4)
    x,y=45*mm,104*mm
    c.setFillColor(colors.HexColor('#C6E0B4')); c.roundRect(x,y,75,36,4,fill=1); hole(c,x+12,y+18,10); hole(c,x+58,y+10,4); hole(c,x+58,y+26,4)
    dim_h(c,x,x+75,y-11,'75',y); dim_v(c,x+86,y,y+36,'36',x+75); dim_h(c,x+58,y+75,y+47,'17',y+36)
    txt(c,'P05 掌座（1 件）',45*mm,151*mm,10,True); txt(c,'厚 12；腕轴孔 Ø10；2 x Ø4 夹爪孔，孔距 16',45*mm,144*mm,7)
    # finger
    fx,fy=154*mm,102*mm
    c.setFillColor(colors.HexColor('#F4B183')); c.roundRect(fx,fy,70,14,4,fill=1); c.rect(fx+56,fy+10,14,25,fill=1); hole(c,fx+10,fy+7,4)
    dim_h(c,fx,fx+70,fy-12,'70',fy); dim_v(c,fx+81,fy,fy+14,'14',fx+70); dim_v(c,fx+64,fy+14,fy+35,'21',fx+70)
    txt(c,'P06 夹爪手指（2 件，镜像）',154*mm,151*mm,10,True); txt(c,'厚 8；安装孔 Ø4；钩高 21；末端圆角 R3',154*mm,144*mm,7)
    note(c,30*mm,47*mm,['P05：轮廓拉伸 12，再以孔向导添加 1 个 Ø10 和 2 个 Ø4。','P06：在前视面画 L 形轮廓后拉伸 8；第二件在装配体中镜像。','夹爪不设驱动机构，作为固定开口夹具；适合入门装配训练。'])

def page5(c):
    title(c,'装配与教学任务单','建议 2-3 课时完成：零件建模 → 装配 → 工程图',5)
    tasks=[
        ('01','建模','按 P01-P06 顺序建零件。孔径必须与图纸一致；每个零件另存为独立 .SLDPRT。'),
        ('02','子装配','将两只 P06 安装到 P05：Ø4 同心配合 + 侧面重合配合。'),
        ('03','主装配','固定 P01；P02 底面与 P01 顶面重合；各连杆用 M10 螺栓同轴。'),
        ('04','限位','肩/肘/腕关节分别添加限位角度配合，推荐 ±45°、0-120°、±60°。'),
        ('05','工程图','从 P03 生成 A4 工程图：正视、俯视、等轴测，标全长度、孔距、孔径、厚度。'),
    ]
    y=145*mm
    for n,h,b in tasks:
        c.setFillColor(colors.HexColor('#D9E2F3')); c.roundRect(22*mm,y-4,20,20,3,fill=1,stroke=0); txt(c,n,22*mm+4,y+2,8,True)
        txt(c,h,33*mm,y+6,10,True); txt(c,b,33*mm,y-5,8); y-=27*mm
    note(c,175*mm,144*mm,['提交清单：','□ 6 个零件文件（P06 可镜像生成）','□ 1 个主装配 .SLDASM','□ P03 工程图 PDF','□ 装配体爆炸视图截图','评价重点：尺寸正确、配合完整、特征树清晰。'])
    note(c,175*mm,67*mm,['教师提示：','- 初学者可先不做倒角和圆角。','- 3D 打印时将所有 Ø10 孔改为 Ø10.2。','- 若无 M10 紧固件，可使用 SolidWorks Toolbox 虚拟件。','- 本图纸用于课堂建模/装配练习，不作承载或安全用途。'])

c = canvas.Canvas(str(OUT), pagesize=landscape(A4))
c.setTitle('Beginner Robot Arm - SolidWorks Drawing Package')
for fn in (page1,page2,page3,page4,page5):
    fn(c); c.showPage()
c.save()
print(OUT)
