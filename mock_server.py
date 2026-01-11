from http.server import SimpleHTTPRequestHandler, HTTPServer
import os
import random

# 确保图片目录存在
IMAGE_DIR = 'pictures'
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)

# 获取图片列表
IMAGES = [f for f in os.listdir(IMAGE_DIR) if f.startswith('picture-')]

# ==============================================================================
# 🟢 用户配置区域：请将 AI 生成的数据粘贴到下方的 CUSTOM_DATA 中
# 提示：确保 "image" 字段的文件名在 pictures 文件夹中真实存在
# ==============================================================================
CUSTOM_DATA = [
    # 示例数据 (请保留或替换):
{
    "id": 2,
    "image": "picture-2.jpg",
    "title": "谁懂啊！这只小刺猬就是我崩溃的日常…",
    "content": "看到这只小刺猬直接鼻酸了🥺\n咬着牙扛超大黑莓说“再坚持一点点”，没稳住瞬间崩掉的样子——这不就是我赶due/加班到临界点的本人吗！\n努力到撑不住时，真的会像它一样蹲在原地爆哭…\n但最后那句“现在不开心也没关系”，突然就被戳到了💧\n偶尔停下来喘口气，根本不是认输啦~ \n#治愈漫画 #情绪树洞 #当代年轻人的崩溃瞬间",
    "author": "软乎乎小栗"
},{
    "id": 4,
    "image": "picture-4.jpg",
    "title": "这个漫画直接把我看破防了…谁没强撑过啊",
    "content": "看到这个背行囊的小孩嘴硬说“只是小裂缝，我能修好”时，直接代入本人了💔\n总觉得自己能扛住所有糟心事，咬着牙想摁住“裂缝”，结果“咔嚓”全崩了——蹲在碎局里哭的样子，就是我硬撑到极限的瞬间啊！\n直到小老鼠凑过来，他才松口“或许不是所有都能修好”——原来不用逼自己接住所有破碎啊…\n#治愈漫画 #情绪共鸣 #当代人的崩溃时刻",
    "author": "软乎乎小栗"
},
{
    "id": 5,
    "image": "picture-5.jpg",
    "title": "这只小刺猬的陪伴，是我今天的情绪解药🥺",
    "content": "坐在长椅掉眼泪时，小刺猬安安静静陪着；绷不住大哭时，它凑过来轻轻蹭蹭——这种不说话的温柔真的戳心窝！\n从崩溃到蹲海边看日落平静，原来难过不用硬撑“好起来”，有个小身影陪着就够暖了✨\n#治愈系漫画 #被小动物治愈的瞬间 #情绪树洞",
    "author": "软乎乎小栗"
},{
    "id": 6,
    "image": "picture-6.jpg",
    "title": "这只小老鼠的崩溃，是我本人没错了",
    "content": "最喜欢的杯子碎了，嘴硬说“一点胶水就能修好”，结果越补越糟，直接蹲在地上爆哭——“为什么什么都这么难啊”，这句话直接戳中最近的情绪了💧\n直到另一只老鼠递来纸巾说“难过也没关系”，突然就被安慰到：原来不用逼自己接住所有狼狈，允许崩溃也是放过自己~ \n#治愈漫画 #情绪共鸣 #成年人的小崩溃",
    "author": "软乎乎小栗"
},{
    "id": 7,
    "image": "picture-7.jpg",
    "title": "谁懂啊！这个“微小崩溃”漫画，就是我每天的情绪实录",
    "content": "笔记本里这组小人的状态，精准踩中我的日常内耗：从默默发呆低落，到皱着眉憋委屈，最后抱着膝盖掉眼泪——那些说不出口的小情绪，就这么被画得明明白白🥺 原来“一点点垮掉”的感觉，不是我一个人才有啊~ \n#治愈漫画 #情绪内耗 #当代人的小委屈",
    "author": "软乎乎小栗"
},
{
    "id": 8,
    "image": "picture-8.jpg",
    "title": "这只小刺猬的鞋带崩了，我直接看哭了…",
    "content": "咬着牙系鞋带结果“啪”地断掉，瞬间蹲在原地爆哭——这不就是我努力到一半突然垮掉的样子吗💧 直到穿毛衣的小伙伴蹲下来帮它系好鞋带，才突然懂：崩溃时有人递来的温柔，真的能接住所有狼狈~ \n#治愈漫画 #被温柔戳中 #小刺猬的情绪日记",
    "author": "软乎乎小栗"
},
{
    "id": 9,
    "image": "picture-9.jpg",
    "title": "这只小仓鼠的陪伴，是我今天的情绪解药",
    "content": "蹲在角落掉眼泪时，小仓鼠叼着零食凑过来；崩到把玩具碰掉时，它又乖乖蹭到身边——最后那句“IT'S OKAY”，直接把我看软了🥺 原来难过时不用讲大道理，有个小身影陪着就够暖了~ \n#治愈漫画 #被小动物治愈 #情绪树洞",
    "author": "软乎乎小栗"
},{
    "id": 10,
    "image": "picture-10.jpg",
    "title": "这只小仓鼠的“没关系”，是我今天的情绪解药🥺",
    "content": "蹲在角落掉眼泪的时候，小仓鼠叼着零食凑过来；崩到碰掉玩具时，它又乖乖蹭到身边——最后那句“IT'S OKAY”，直接把我看软了！原来难过时不用讲大道理，有个小身影陪着就够暖~ \n#治愈漫画 #被小动物治愈 #情绪树洞",
    "author": "软乎乎小栗"
},
{
    "id": 11,
    "image": "picture-11.jpg",
    "title": "这只小刺猬的崩溃，被温柔稳稳接住了啊💧",
    "content": "被黑影吓到缩成一团、蹲在原地冒“情绪乌云”，直到那双手轻轻托住它——最后一起躲在“小被子”里的画面，直接戳中我：原来崩溃时的温柔接住，能把所有委屈都揉软~ \n#治愈漫画 #温柔瞬间 #小刺猬的情绪日记",
    "author": "软乎乎小栗"
},
{
    "id": 12,
    "image": "picture-12.jpg",
    "title": "谁懂啊！这只小狗就是我的情绪充电宝✨",
    "content": "坐在长椅上闷着低落，小狗安安静静陪着；崩到捂着脸掉眼泪时，它凑过来扒拉我的手——最后摸着它脑袋笑出来的瞬间，好像所有乌云都散了~这就是被小狗治愈的感觉吧！ \n#治愈漫画 #小狗治愈一切 #当代人的情绪解药",
    "author": "软乎乎小栗"
},
{
    "id": 13,
    "image": "picture-13.jpg",
    "title": "“今日份崩溃”被小动物围观，怎么还越崩越暖啊😂",
    "content": "笑着笑着突然崩了，结果窗边松鼠、屏幕里刺猬、身边金毛全围过来了——连小兔子都慌慌张张看我，最后趴在桌上还有小仓鼠蹲杯子里陪我…崩溃被一群小家伙围观，委屈都变成软乎乎的暖了~ \n#治愈漫画 #小动物治愈 #今日份情绪",
    "author": "软乎乎小栗"
},
{
    "id": 14,
    "image": "picture-14.jpg",
    "title": "这只搭窝的小刺猬，是我赶方案到凌晨的样子没错了",
    "content": "兴致勃勃搭好的窝“哗啦”塌了，咬着牙重新搭、越搭越急，最后蹲在地上爆哭喊“我不干了”——这简直是我赶方案改到第8版又被打回的崩溃实录！谁没为点小事拼尽全力又突然垮掉过啊🥺 \n#治愈漫画 #当代人的小崩溃 #情绪共鸣",
    "author": "软乎乎小栗"
},{
    "id": 15,
    "image": "picture-15.jpg",
    "title": "这个荒漠里的崩溃，是我独处时的情绪缩影",
    "content": "笔记本里这组漫画直接戳中我独处时的崩溃：站在空落落的荒漠里发愣，眼泪悄悄掉下来，直到蹲在雨里裹紧自己——最后心里那颗碎掉的爱心，像极了独处时安静又汹涌的委屈🥺 原来一个人的崩溃，是连哭都很安静的啊~ \n#治愈漫画 #独处情绪 #崩溃瞬间",
    "author": "软乎乎小栗"
},
{
    "id": 16,
    "image": "picture-16.jpg",
    "title": "这句‘崩溃也没关系’，直接给我整破防了",
    "content": "蹲在那闷着低落的时候，突然下起雨来忍不住掉泪，结果小松鼠叼着叶子凑过来遮雨——最后冒出的小花和那句‘Sometimes it's okay to fall apart’，直接把我暖哭了💧 原来不用硬撑着‘没事’，崩溃也可以是被允许的啊~ \n#治愈漫画 #温柔标语 #情绪解药",
    "author": "软乎乎小栗"
},
{
    "id": 17,
    "image": "picture-17.jpg",
    "title": "这只小老鼠，是我崩溃时的‘情绪小救星’",
    "content": "房间乱糟糟的时候，蹲在那掉眼泪的委屈谁懂啊？结果小老鼠悄悄从角落钻出来，轻轻凑到身边——最后把它捧在手里的瞬间，心里的乌云好像都散了🥺 小生命的陪伴，真的是崩溃时最软的安慰~ \n#治愈漫画 #小老鼠的治愈 #情绪树洞",
    "author": "软乎乎小栗"
},
{
    "id": 18,
    "image": "picture-18.jpg",
    "title": "小狗的‘扒拉一下’，是治愈崩溃的最好办法",
    "content": "赶工赶得抓头发崩溃的时候，小狗悄悄扒拉我的胳膊——凑过去抱一下的瞬间，所有委屈好像都被它的毛毛接住了✨ 谁懂啊，小狗的出现，就是把崩溃调成‘被治愈’模式的开关~ \n#治愈漫画 #小狗治愈一切 #情绪充电宝",
    "author": "软乎乎小栗"
},
{
    "id": 19,
    "image": "picture-19.jpg",
    "title": "这只小刺猬的崩溃，被这双手稳稳接住了",
    "content": "被黑影吓得缩成一团，蹲在那掉眼泪的小刺猬，像极了我被坏情绪裹住的样子🥺 直到那双手轻轻托住它，最后一起躲在软软的‘小被子’里——被接住的崩溃，好像瞬间就没那么难捱了~ \n#治愈漫画 #被温柔接住 #小刺猬的情绪"
,
    "author": "软乎乎小栗"
}
    # 在这里粘贴你的更多数据...
]
# ==============================================================================

def get_data_list():
    """获取数据列表（优先使用用户配置）"""
    if CUSTOM_DATA:
        return CUSTOM_DATA
    
    # 如果用户没填，自动生成默认数据
    default_data = []
    for i in range(1, 21):
        # 尝试智能匹配图片 (picture-1.jpg 对应 id=1)
        target_img = f"picture-{i}.jpg"
        img_name = target_img if target_img in IMAGES else (random.choice(IMAGES) if IMAGES else 'default.jpg')
        
        default_data.append({
            "id": i,
            "image": img_name,
            "title": f"打工人的崩溃瞬间 No.{i}",
            "content": f"这是第 {i} 篇关于情绪崩溃的日记。\n老板今天又让我改需求了，真的好想离职啊...\n#打工人 #情绪稳定",
            "author": f"用户_{random.randint(1000,9999)}"
        })
    return default_data

class MockHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        data_list = get_data_list()
        
        # 1. 模拟首页/搜索页
        if self.path == '/' or self.path.startswith('/explore'):
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            html = """
            <html>
            <head>
                <title>小红书(Mock版)</title>
                <style>
                    .note-container { display: flex; flex-wrap: wrap; gap: 20px; padding: 20px; }
                    .note-item { border: 1px solid #ddd; border-radius: 8px; width: 200px; padding: 10px; cursor: pointer; }
                    .note-item img { width: 100%; height: 200px; object-fit: cover; border-radius: 4px; }
                    .note-title { font-weight: bold; margin-top: 10px; }
                </style>
            </head>
            <body>
                <h1>搜索结果: "情绪日常"</h1>
                <div class="note-container">
            """
            
            for item in data_list:
                html += f"""
                <section class="note-item">
                    <a href="/detail/{item['id']}">
                        <img src="/pictures/{item['image']}" alt="封面">
                        <div class="title">{item['title']}</div>
                    </a>
                </section>
                """
            
            html += """
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode('utf-8'))

        # 2. 模拟详情页
        elif self.path.startswith('/detail/'):
            note_id_str = self.path.split('/')[-1]
            try:
                note_id = int(note_id_str)
                # 查找对应的 item
                item = next((x for x in data_list if x['id'] == note_id), None)
            except ValueError:
                item = None
            
            if not item:
                self.send_error(404, "Note Not Found")
                return

            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            html = f"""
            <html>
            <head>
                <title>{item['title']}</title>
                <style>
                    body {{ font-family: sans-serif; background-color: #f8f8f8; padding: 20px; }}
                    .content-container {{ max-width: 600px; margin: 0 auto; background: white; padding: 20px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
                    .user-info {{ display: flex; align-items: center; margin-bottom: 15px; }}
                    .avatar {{ width: 40px; height: 40px; border-radius: 50%; background: #ddd; margin-right: 10px; }}
                    .username {{ font-weight: bold; color: #333; }}
                    .note-image {{ width: 100%; border-radius: 8px; margin-bottom: 15px; }}
                    .note-title {{ font-size: 18px; font-weight: bold; margin-bottom: 10px; color: #333; }}
                    .note-desc {{ font-size: 14px; line-height: 1.6; color: #666; white-space: pre-wrap; }}
                    .tags {{ color: #1e80ff; margin-top: 10px; font-size: 14px; }}
                </style>
            </head>
            <body>
                <div class="content-container">
                    <!-- 用户信息 -->
                    <div class="user-info">
                        <div class="avatar"></div>
                        <div class="username">{item.get('author', '匿名用户')}</div>
                    </div>

                    <!-- 1. 图片 (六格漫画) -->
                    <img class="note-image" src="/pictures/{item['image']}" alt="笔记内容">

                    <!-- 2. 标题 -->
                    <div class="note-title">{item['title']}</div>

                    <!-- 3. 内容 -->
                    <div class="note-desc">{item['content']}</div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode('utf-8'))

        # 3. 静态文件服务 (图片)
        elif self.path.startswith('/pictures/'):
            super().do_GET()
            
        else:
            self.send_error(404, "Not Found")

if __name__ == '__main__':
    print("🚀 Mock Server running on http://localhost:8000")
    print("请不要关闭此窗口...")
    server = HTTPServer(('localhost', 8000), MockHandler)
    server.serve_forever()
