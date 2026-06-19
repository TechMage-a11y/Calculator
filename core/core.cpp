#include <pch.h>
#include <sstream>
#include <cmath>
#include <string>
using namespace std;

#if defined(_WIN32) || defined(_WIN64)
#define EXPORT extern "C" __declspec(dllexport)
#else
#define EXPORT extern "C" __attribute__((visibility("default")))
#endif

double calculate_basic(double a, char op, double b) {
    if (op == '+') return a + b;
    if (op == '-') return a - b;
    if (op == '*') return a * b;
    if (op == '/') return b != 0.0 ? a / b : 0.0;
    if (op == '^') return std::pow(a, b);
    return b;
}

EXPORT double __cdecl calculate_string(const char* expression) {
    if (!expression) return 0.0;

    std::string expr(expression);

    if (expr.find("sin") == 0) {
        double val = stod(expr.substr(4, expr.length() - 5));
        return sin(val);
    }
    if (expr.find("cos") == 0) {
        double val = stod(expr.substr(4, expr.length() - 5));
        return cos(val);
    }
    if (expr.find("tan") == 0) {
        double val = stod(expr.substr(4, expr.length() - 5));
        return tan(val);
    }
    if (expr.find("√") == 0) {
        double val = stod(expr.substr(3, expr.length() - 4));
        return val >= 0.0 ? sqrt(val) : 0.0;
    }

    stringstream ss(expr);
    double result = 0.0;
    double next_num = 0.0;
    char op = ' ';

    if (ss >> result) {
        while (ss >> op >> next_num) {
            result = calculate_basic(result, op, next_num);
        }
    }

    return result;
}