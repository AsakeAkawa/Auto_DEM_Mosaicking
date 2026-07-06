"""
DEM Raster Mosaic Tool / DEM 栅格拼接工具
===========================================
Mosaic (stitch) multiple DEM raster tiles into a single GeoTIFF file.
将多个 DEM 栅格分幅文件拼接为单个 GeoTIFF 文件。

Dependencies / 依赖: GDAL (osgeo)
"""

import os
import argparse
import tempfile
from osgeo import gdal


def mosaic_rasters(input_dir, output_path, extension='.img', output_format='GTiff'):
    """
    Mosaic all raster files with the given extension in a directory into one output file.
    将目录内所有指定扩展名的栅格文件拼接为一个输出文件。

    Parameters / 参数
    ----------
    input_dir : str
        Directory containing input raster tiles / 包含输入栅格分幅文件的目录。
    output_path : str
        Path for the output mosaic file / 输出拼接文件的路径。
    extension : str
        File extension filter (default '.img') / 文件扩展名过滤（默认 '.img'）。
    output_format : str
        GDAL output format driver name (default 'GTiff', use 'HFA' for .img) /
        GDAL 输出格式驱动名（默认 'GTiff'，输出 .img 请用 'HFA'）。
    """
    # Collect files matching the extension / 收集匹配扩展名的文件
    raster_files = [
        os.path.join(input_dir, f)
        for f in os.listdir(input_dir)
        if f.endswith(extension)
    ]

    if not raster_files:
        raise FileNotFoundError(
            f"No '{extension}' files found in: {input_dir}\n"
            f"未找到 '{extension}' 文件，请检查路径和扩展名。"
        )

    print(f"Found {len(raster_files)} '{extension}' tile(s), building mosaic...\n"
          f"找到 {len(raster_files)} 个 '{extension}' 分幅文件，开始拼接...")

    # Build VRT from input tiles / 从输入分幅构建虚拟栅格 (VRT)
    # GDAL automatically reads georeferencing from each .img header.
    # GDAL 自动从每个 .img 头文件读取坐标信息。
    tmp = tempfile.NamedTemporaryFile(suffix='.vrt', delete=False)
    vrt_path = tmp.name
    tmp.close()

    try:
        vrt = gdal.BuildVRT(vrt_path, raster_files)
        if vrt is None:
            raise RuntimeError("BuildVRT failed / 虚拟栅格构建失败")
        vrt = None  # flush & close / 刷新并关闭

        # Translate VRT to output format / 将 VRT 转为输出格式
        opts = gdal.TranslateOptions(
            format=output_format,
            creationOptions=['COMPRESS=LZW', 'TILED=YES']
        )
        ds = gdal.Translate(output_path, vrt_path, options=opts)
        if ds is None:
            raise RuntimeError("Translate failed / 格式转换失败")
        ds = None
    finally:
        # Clean up temp VRT / 清理临时 VRT 文件
        if os.path.exists(vrt_path):
            os.remove(vrt_path)

    print(f"Mosaic complete: {output_path}\n拼接完成：{output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Mosaic DEM raster tiles into a single GeoTIFF / 将 DEM 栅格分幅拼接为单个 GeoTIFF'
    )
    parser.add_argument(
        'input_dir', nargs='?', default='.',
        help='Directory containing raster tiles (default: .) / 包含栅格分幅文件的目录（默认：.）'
    )
    parser.add_argument(
        '-o', '--output', default='merged_dem.tif',
        help='Output file path (default: merged_dem.tif) / 输出文件路径（默认：merged_dem.tif）'
    )
    parser.add_argument(
        '-e', '--extension', default='.img',
        help='Input file extension filter (default: .img) / 输入文件扩展名过滤（默认：.img）'
    )
    parser.add_argument(
        '-f', '--format', default='GTiff',
        help='Output GDAL format: GTiff, HFA, etc. (default: GTiff) / 输出格式（默认：GTiff）'
    )

    args = parser.parse_args()
    mosaic_rasters(args.input_dir, args.output, args.extension, args.format)


if __name__ == '__main__':
    main()
