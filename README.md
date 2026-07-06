# DEM Joint — DEM Raster Mosaic Tool / DEM 栅格拼接工具

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)

Stitch multiple DEM raster tiles (ASTER GDEM, SRTM, etc.) into a single GeoTIFF file via the command line.
通过命令行将多个 DEM 栅格分幅（ASTER GDEM、SRTM 等）拼接为单个 GeoTIFF 文件。

## Features / 功能

- **Auto georeferencing** — reads coordinate info from `.img` headers automatically, no manual alignment needed.
  **自动空间参考** — 自动读取 `.img` 头文件中的坐标信息，无需手动配准。
- **Multiple output formats** — GeoTIFF (default), HFA/ERDAS Imagine (`.img`), and any GDAL-supported format.
  **多格式输出** — 支持 GeoTIFF（默认）、HFA/ERDAS Imagine（`.img`）及 GDAL 支持的所有格式。
- **LZW compression** — lossless compression to keep file sizes reasonable.
  **LZW 无损压缩** — 输出文件体积可控。
- **Tiled output** — tiled GeoTIFF for efficient partial reads in GIS software.
  **分块存储** — 分块 GeoTIFF，GIS 软件中局部读取更高效。

## Requirements / 依赖

- Python 3.7+
- [GDAL](https://gdal.org/) (`pip install gdal` or install via conda / OSGeo4W)
  建议通过 conda 或 OSGeo4W 安装 GDAL

```bash
pip install -r requirements.txt
```

> **Note / 注意:** `pip install gdal` may fail on Windows. Recommended to install via conda:
> `pip install gdal` 在 Windows 上可能失败，建议用 conda 安装：
> ```bash
> conda install -c conda-forge gdal
> ```

## Usage / 用法

```bash
# Mosaic all .img files in current directory (default output: merged_dem.tif)
# 在当前目录运行，拼接所有 .img 文件（默认输出 merged_dem.tif）
python dem_joint.py

# Specify input directory / 指定输入目录
python dem_joint.py /path/to/tiles/

# Custom output and format / 自定义输出和格式
python dem_joint.py ./tiles -o result.tif -e .tif -f GTiff

# Output as ERDAS Imagine (.img) / 输出为 ERDAS Imagine (.img) 格式
python dem_joint.py ./tiles -o result.img -f HFA
```

### Options / 参数

| Flag / 参数 | Description / 说明 | Default / 默认值 |
|---|---|---|
| `input_dir` | Directory with raster tiles / 栅格分幅所在目录 | `.` |
| `-o`, `--output` | Output file path / 输出文件路径 | `merged_dem.tif` |
| `-e`, `--extension` | Input file extension / 输入文件扩展名 | `.img` |
| `-f`, `--format` | GDAL output format / 输出 GDAL 格式 | `GTiff` |

## Example / 示例

The following example merges 12 ASTER GDEM v2 tiles (N38°–N41°, E115°–E117°) covering the northern Taihang Mountains region, China.

以下示例拼接了覆盖中国太行山北段（N38°–N41°, E115°–E117°）的 12 幅 ASTER GDEM v2 分幅。

![Mosaic Result](result_example.jpg)

## License / 许可证

MIT License — see [LICENSE](LICENSE) for details.
