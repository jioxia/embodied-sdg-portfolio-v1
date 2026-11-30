// #include <pybind11/pybind11.h>
#include "../include/joint.h"
#include <iostream>



Joint::Joint(const std::string& name, const std::string& type)
    :name_(name), type_(type) {}

    const std::string& Joint::name() const {return name_;}
    const std::string& Joint::type() const {return type_;}
    const std::string& Joint::parent() const {return parent_;}
    const std::string& Joint::child() const {return child_;}

    void Joint::setParent(const std::string& parent) {parent_ = parent;}
    void Joint::setChild(const std::string& child) {child_ = child;}
    void Joint::setName(const std::string& name) {name_ = name;}
    void Joint::setType(const std::string& type) {type_ = type;}
    //  打印
    void Joint::printJoint() const{
        std::cout << "Joint: " << name_ << "\n"
                << " type: " << type_ << "\n"
                << " parent: " << parent_ << "\n"
                << " child: " << child_ << "\n";
}