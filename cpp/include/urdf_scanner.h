
#pragma once
#include <filesystem>
#include <vector>
#include "urdf_parser.h"

namespace urdf_scanner{
    // 扫描目录下的所有 .urdf 文件，返回解析结果
    std::vector < std::pair < std::string, std::vector<Joint>>> scan_directory(const std::filesystem::path& dir);
    std::vector < std::string > list_urdf_files(const std::string& dir);
}