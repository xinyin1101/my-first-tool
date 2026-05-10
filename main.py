# 这是我的第一个开源项目：文件批量重命名小工具
import os

def rename_files(folder_path, prefix):
    # 遍历文件夹里的所有文件
    for index, filename in enumerate(os.listdir(folder_path)):
        # 分离文件名和后缀
        name, ext = os.path.splitext(filename)
        # 生成新文件名
        new_filename = f"{prefix}_{index+1}{ext}"
        # 重命名文件
        os.rename(
            os.path.join(folder_path, filename),
            os.path.join(folder_path, new_filename)
        )
    print("✅ 所有文件重命名完成！")

if __name__ == "__main__":
    folder = input("请输入要处理的文件夹路径：")
    prefix = input("请输入文件名前缀（比如 照片）：")
    rename_files(folder, prefix)