import os
import shutil
import json
import hashlib
from typing import List, Dict, Set
from PIL import Image

class Cleaner:
    def __init__(self):
        self.raw_dir = 'data/raw_images'
        self.clean_dir = 'data/clean_data'
        
        # 阈值配置
        self.MIN_WIDTH = 500
        self.MIN_HEIGHT = 500
        self.MIN_FILE_SIZE = 10 * 1024  # 10KB
        
        # 去重记录
        self.seen_img_md5: Set[str] = set()
        self.seen_titles: Set[str] = set()

        # 确保输出目录存在
        if os.path.exists(self.clean_dir):
            shutil.rmtree(self.clean_dir)
        os.makedirs(self.clean_dir)

    def start(self):
        print("🧹 [Cleaner] 开始数据清洗任务...")
        
        if not os.path.exists(self.raw_dir):
            print(f"❌ [Error] 源目录 {self.raw_dir} 不存在")
            return

        # 获取所有笔记文件夹
        note_dirs = [d for d in os.listdir(self.raw_dir) if os.path.isdir(os.path.join(self.raw_dir, d))]
        print(f"📊 [Scan] 扫描到 {len(note_dirs)} 条原始数据")

        success_count = 0
        fail_count = 0
        skip_count = 0

        for note_dir in note_dirs:
            full_path = os.path.join(self.raw_dir, note_dir)
            result = self._process_single_note(full_path)
            
            if result == 'success':
                success_count += 1
            elif result == 'fail':
                fail_count += 1
            elif result == 'skip':
                skip_count += 1

        print(f"\n✅ [Done] 清洗完成")
        print(f"   - 成功: {success_count}")
        print(f"   - 失败: {fail_count} (质量不达标)")
        print(f"   - 跳过: {skip_count} (重复数据)")
        print(f"   - 结果保存在: {self.clean_dir}")

    def _process_single_note(self, note_path: str) -> str:
        """
        处理单个笔记文件夹
        返回状态: 'success', 'fail', 'skip'
        """
        note_name = os.path.basename(note_path)
        
        # 1. 检查必要文件是否存在
        meta_path = os.path.join(note_path, 'metadata.json')
        img_path = os.path.join(note_path, '1.jpg') # 目前只处理单图

        if not os.path.exists(meta_path) or not os.path.exists(img_path):
            print(f"   ⚠️ [Missing] {note_name} 文件缺失")
            return 'fail'

        # 2. 读取元数据并去重
        try:
            with open(meta_path, 'r', encoding='utf-8') as f:
                meta = json.load(f)
        except Exception:
            print(f"   ⚠️ [JsonError] {note_name} 元数据损坏")
            return 'fail'

        title = meta.get('title', '')
        if title in self.seen_titles:
            print(f"   ⏭️ [DupTitle] {note_name} 标题重复")
            return 'skip'
        
        # 3. 校验图片质量 & 计算 MD5
        try:
            with Image.open(img_path) as img:
                # 校验格式
                if img.format not in ['JPEG', 'PNG', 'WEBP']:
                    print(f"   ⚠️ [Format] {note_name} 格式不支持 ({img.format})")
                    return 'fail'
                
                # 校验分辨率
                w, h = img.size
                if w < self.MIN_WIDTH or h < self.MIN_HEIGHT:
                    print(f"   ⚠️ [LowRes] {note_name} 分辨率过低 ({w}x{h})")
                    return 'fail'
                
                # 校验文件大小
                file_size = os.path.getsize(img_path)
                if file_size < self.MIN_FILE_SIZE:
                    print(f"   ⚠️ [SmallFile] {note_name} 文件过小 ({file_size/1024:.1f}KB)")
                    return 'fail'

                # 计算 MD5 (读取文件二进制)
                with open(img_path, 'rb') as f:
                    file_hash = hashlib.md5(f.read()).hexdigest()
                
                if file_hash in self.seen_img_md5:
                    print(f"   ⏭️ [DupImg] {note_name} 图片重复")
                    return 'skip'

                # 记录指纹
                self.seen_titles.add(title)
                self.seen_img_md5.add(file_hash)

        except Exception as e:
            print(f"   ⚠️ [ImgError] {note_name} 图片损坏: {e}")
            return 'fail'

        # 4. 通过校验，复制到目标目录
        target_dir = os.path.join(self.clean_dir, note_name)
        os.makedirs(target_dir, exist_ok=True)
        shutil.copy2(meta_path, os.path.join(target_dir, 'metadata.json'))
        shutil.copy2(img_path, os.path.join(target_dir, '1.jpg'))
        
        return 'success'

if __name__ == "__main__":
    cleaner = Cleaner()
    cleaner.start()
