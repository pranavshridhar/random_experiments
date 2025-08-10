
#include <iostream>
#include <cstdlib>

int main() {
    srand(42);
    for (int i = 0; i < 5; i++) {
        int r = rand();
        std::cout << r << " ";
    }
    std::cout << std::endl;
    return 0;
}