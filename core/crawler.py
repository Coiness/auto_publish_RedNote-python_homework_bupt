from DrissionPage import ChromiumPage
import os
import time
from typing import List, Dict

class Crawler:
    def __init__(self):
        # 初始化浏览器对象
        self.dp = ChromiumPage()
        # Mock Server 不需要 Cookie
        
        # 确保数据目录存在
        os.makedirs('data/raw_images', exist_ok=True)

    def start(self):
        """
        Mock 版主流程：直接访问本地服务 -> 解析列表 -> 解析详情 -> 下载
        """
        print(f"🚀 [Crawler] 开始 Mock 抓取任务...")
        
        # 1. 访问 Mock 首页 (模拟搜索结果)
        target_url = 'http://localhost:8000/explore'
        try:
            self.dp.get(target_url)
            print(f"✅ [Access] 已访问 {target_url}")
        except Exception:
            print("❌ [Error] 无法访问 Mock Server，请检查是否已运行 `python mock_server.py`")
            return

        # 2. 解析列表页
        data_list = self._parse_list_page()
        print(f"✅ [List] 发现 {len(data_list)} 条笔记")

        # 3. 遍历详情页并下载
        for idx, item in enumerate(data_list):
            print(f"\n🔄 [Process] ({idx+1}/{len(data_list)}) 正在处理: {item['title']}")
            self._process_detail_page(item)
            
            # 模拟一点延迟，假装在努力工作
            time.sleep(0.5)

    def _parse_list_page(self) -> List[Dict]:
        """
        解析 Mock Server 的列表页
        HTML结构参考 mock_server.py: <section class="note-item">...
        """
        results = []
        try:
            # 获取所有的笔记卡片
            note_cards = self.dp.eles('.note-item')
            
            for card in note_cards:
                # 提取标题
                title = card.ele('.title').text
                # 提取详情页链接
                link = card.ele('tag:a').attr('href')
                
                if link:
                    # 补全 URL
                    if not link.startswith('http'):
                        link = f"http://localhost:8000{link}"
                    
                    results.append({
                        "title": title,
                        "detail_url": link
                    })
        except Exception as e:
            print(f"❌ [Parse] 列表解析异常: {e}")
            
        return results

    def _process_detail_page(self, item: Dict):
        """
        进入详情页，抓取单张六格漫画及元数据
        """
        tab = None
        try:
            # 打开新标签页访问详情 (避免频繁后退)
            tab = self.dp.new_tab(item['detail_url'])
            
            # 1. 获取图片链接 (单张)
            # ele() 方法本身就会等待元素出现 (默认 timeout=10s，这里我们设置短一点)
            img_ele = tab.ele('.note-image', timeout=2)
            
            if not img_ele:
                print(f"   ⚠️ 未找到图片元素，可能页面加载失败")
                return

            img_url = img_ele.attr('src')
            
            if not img_url:
                print(f"   ⚠️ 图片链接为空")
                return

            if not img_url.startswith('http'):
                img_url = f"http://localhost:8000{img_url}"
            
            print(f"   📸 发现 1 张六格漫画，准备下载...")
            
            # 创建该笔记的文件夹
            safe_title = item['title'].replace(' ', '_')
            save_dir = f"data/raw_images/{safe_title}"
            os.makedirs(save_dir, exist_ok=True)
            
            # 下载图片
            # save_path = os.path.join(save_dir, "1.jpg")
            # tab.download(img_url, save_path) <-- 错误用法，导致生成文件夹
            
            # 正确用法：指定目录和重命名
            tab.download(img_url, goal_path=save_dir, rename="1.jpg")
            
            # 2. 获取其他元数据 (标题、内容、作者)
            title = tab.ele('.note-title').text
            content = tab.ele('.note-desc').text
            author = tab.ele('.username').text
            
            # 保存元数据
            metadata = {
                "title": title,
                "content": content,
                "author": author,
                "origin_url": item['detail_url'],
                "images": ["1.jpg"]
            }
            
            import json
            with open(os.path.join(save_dir, "metadata.json"), "w", encoding="utf-8") as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)
                
            print(f"   ✅ 下载完成: {save_dir}/1.jpg (含元数据)")
            
            # 关闭标签页
            tab.close()
            
        except Exception as e:
            print(f"   ⚠️ 详情页处理失败: {e}")
            # 确保标签页被关闭，防止内存泄漏
            if tab:
                tab.close()

if __name__ == "__main__":
    crawler = Crawler()
    crawler.start()
