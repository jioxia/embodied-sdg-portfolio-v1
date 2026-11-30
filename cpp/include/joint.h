#ifndef JOINT_H
#define JOINT_H


#include <string>

//  数据结构
class Joint{   // 定义一个聚合类型，成员默认public → class
public:
    Joint() = default;
    Joint(const std::string& name, const std::string& type);
    const std::string& name() const;
    const std::string& type() const;
    const std::string& parent() const;
    const std::string& child() const;
    void setName(const std::string& name);
    void setType(const std::string& type);
    void setParent(const std::string& parent);
    void setChild(const std::string& child);
    void printJoint() const;

private:
    std::string name_;   // 关节名
    std::string type_;   // 关节类型
    std::string parent_; // 父链接名
    std::string child_;  // 子链接名
};


#endif