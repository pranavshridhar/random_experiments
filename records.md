# Results



## Code
```cpp
#include <iostream>
#include <cstdlib>
using namespace std;

int main() {
    srand(42);
    for (int i = 0; i < 5; i++) {
        int r = rand() % 1000;
        cout << r << " ";
    }
    cout << endl;
    return 0;
}
```


```
Windows: 175 400 869 56 83
Ubuntu: 166 740 881 241 12
Alpine: 560 839 38 940 848
MacOS: 894 223 9 343 826
```