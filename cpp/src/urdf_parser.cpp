#include "../include/urdf_parser.h"
#include <fstream>  // 文件流
#include <vector>   // 动态数组

//  工具函数：提取属性值
//  从line中找key="value"，返回value
//  例如extractAttribute("<joint name=\"arm\" type=\"revolute\">","name") 返回"arm"
//返回类型:std::string       const引用:函数内不修改, &:按引用传递(不复制字符串，省内存)
std::string extractAttribute(const std::string& line, const std::string& key) {
    std::string pattern = key + "=\"";    // 拼出"key"作为搜索模式
    size_t start = line.find(pattern);  // 在line里找pattern第一次出现的位置
    if (start == std::string::npos) {
        return "";  // 没找到，返回空串
    }
    start += pattern.length();  // 跳过"key"本身，指向value的起始位置
    size_t end = line.find('"', start); // 从start往后找下一个双引号=value的结束
    if (end == std::string::npos) {
        return "";  // 有开头没结尾(畸形输入) → 空串
    }
    return line.substr(start, end - start); // 截取[start, end)这一段的字串
}

//  解析单个joint
//  从lines[start_idx]开始，假设该行包含<joint
//  返回Joint，同时通过end_idx告诉调用这解析到了哪一行
//  参数lines:整个文件的行数组; 参数size_t start_idx:按值传递; size_t& end_idx:输出参数,非const引用
Joint parseJoint(const std::vector<std::string>& lines, size_t start_idx, size_t& end_idx) {
    Joint joint;

    //  解析<joint name="..." type="...">
    joint.setName(extractAttribute(lines[start_idx], "name"));
    joint.setType(extractAttribute(lines[start_idx], "type"));

    //  继续往下读，直到</joint>
    size_t i = start_idx + 1;
    while (i < lines.size()) {
        const std::string& line = lines[i];
        if (line.find("</joint>") != std::string::npos) {
            end_idx = i;    // 记录结束行号(输出参数赋值)
            break;  
        }
        if (line.find("<parent") != std::string::npos) {
            joint.setParent(extractAttribute(line, "link"));
        }
        if (line.find("<child") != std::string::npos) {
            joint.setChild(extractAttribute(line, "link"));
        }
        ++i;
    }
    return joint;
}

//  读文件并按行拆分
std::vector<std::string> readLines(const std::string& filename) {
    std::vector<std::string> lines;
    std::ifstream file(filename);
    if (!file.is_open()) {
        // std::cerr << "无法打开文件：" << filename << std::endl;
        // return lines;
        throw std::runtime_error("无法打开文件:" + filename);
    }

    std::string line;
    while (std::getline(file, line)) {
        lines.push_back(line);
    }
    file.close();   // ifstream其实会自动关闭文件
    return lines;
}

//  解析整个URDF
std::vector<Joint> parseURDF(const std::string& filename) {
    std::vector<Joint> joints;
    std::vector<std::string> lines = readLines(filename);
    std::cout << "[debug] 读到 " << lines.size() << " 行" << std::endl;

    size_t i = 0;
    while (i < lines.size()) {
        if (lines[i].find("<joint") != std::string::npos) {
            size_t end_idx = i;
            Joint joint = parseJoint(lines, i, end_idx);
            joints.push_back(joint);
            i = end_idx + 1;
        } else {
            ++i;
        }

    }
    return joints;
}


