#include <pybind11/pybind11.h>  // pybind11的核心头
#include <pybind11/stl.h>   // 让std::string/std::vector 自动转Python类型
#include <pybind11/stl/filesystem.h>
#include "../include/joint.h"  // myself C++类
#include "../include/urdf_parser.h"    // myself C++类

#include "../include/urdf_scanner.h"

namespace py = pybind11;    // 别名

// PYBIND11_MODULE(模块名, 变量名)
PYBIND11_MODULE(robot_core_py, m) {  // 模块名 robot_core_py，Python里import robot_core_py, 必须和生成的.so文件名一致
    m.doc() = "Robot_core pybind11 bindings";

    py::class_<Joint>(m, "Joint")   // ← Python里看到的类名也是Joint
        // 暴露构造函数：使Python支持Joint()和Joint("name", "type")
        .def(py::init<>())
        .def(py::init<const std::string&, const std::string&>())

        // 暴露getter → Python只读属性Joint.name(不是Joint.name())
        .def_property_readonly("name", &Joint::name)
        .def_property_readonly("type", &Joint::type)
        .def_property_readonly("parent", &Joint::parent)
        .def_property_readonly("child", &Joint::child)

        // 暴露setter → Python方法：j.set_name("x")
        .def("setName", &Joint::setName)
        .def("setType", &Joint::setType)
        .def("setParent", &Joint::setParent)
        .def("setChild", &Joint::setChild)

        // 暴露普通方法
        .def("printJoint", &Joint::printJoint)

        // Python里print(j)时显示的内容
        .def("__repr__", [](const Joint& j) {
            return "Joint(name=" + j.name() + ", type=" + j.type() + ")";
        });

        m.def("parse_urdf", &parseURDF, py::arg("filename"));
        m.def("read_lines", &readLines, py::arg("filename"));

        m.def("scan_directory", &urdf_scanner::scan_directory,
        "Scan a directory for URDF files and return parsed joints");
        m.def("list_urdf_files", &urdf_scanner::list_urdf_files,
        "List all .urdf files in a directory");
}