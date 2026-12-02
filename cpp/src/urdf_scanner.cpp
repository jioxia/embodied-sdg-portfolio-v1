
#include "../include/urdf_scanner.h"

namespace fs = std::filesystem;

std::vector<std::pair<std::string, std::vector<Joint>>> urdf_scanner::scan_directory(const fs::path& dir) {
    std::vector<std::pair<std::string, std::vector<Joint>>> results;
    for(const auto& entry : fs::directory_iterator(dir)) {
        if (entry.path().extension() == ".urdf") {
            std::string name = entry.path().filename().string();
            auto joints = parseURDF(entry.path().string());
            results.emplace_back(name, std::move(joints));
        }
    }
    return results;
}

std::vector<std::string> urdf_scanner::list_urdf_files(const std::string& dir) {
    std::vector<std::string> files;
    std::filesystem::path p(dir);

    // 目录不存在或是空，返回空目录
    if(!fs::exists(dir) || !fs::is_directory(dir)) {
        return files;
    }

    for(const auto& entry : fs::directory_iterator(dir)) {
        if(entry.is_regular_file() && entry.path().extension() == ".urdf") {
            files.push_back(entry.path().string());
        }
    }
    return files;
}