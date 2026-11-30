#ifndef URDF_PARSER_H
#define URDF_PARSER_H

#include "joint.h"
#include <iostream> // 标准输入输出
#include <vector>

//  工具函数：提取属性值
//  从line中找key="value"，返回value
//  例如extractAttribute("<joint name=\"arm\" type=\"revolute\">","name") 返回"arm"
//返回类型:std::string       const引用:函数内不修改, &:按引用传递(不复制字符串，省内存)
std::string extractAttribute(const std::string& line, const std::string& key);

//  解析单个joint
//  从lines[start_idx]开始，假设该行包含<joint
//  返回Joint，同时通过end_idx告诉调用这解析到了哪一行
//  参数lines:整个文件的行数组; 参数size_t start_idx:按值传递; size_t& end_idx:输出参数,非const引用
Joint parseJoint(const std::vector<std::string>& lines, size_t start_idx, size_t& end_idx);

//  读文件并按行拆分
std::vector<std::string> readLines(const std::string& filename);

//  解析整个URDF
std::vector<Joint> parseURDF(const std::string& filename);

#endif

