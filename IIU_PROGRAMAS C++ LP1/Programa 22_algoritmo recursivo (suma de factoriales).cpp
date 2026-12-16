#include<iostream>
using namespace std;

int factorial(int n){
    if (n == 0)
        return 1;
    else
        return factorial(n-1)*n;
}

int suma(int n){
    if (n == 0)
        return 0;
    else
        return suma(n-1)+factorial(n);
}

int main ()
{
    int n;

    cout << "Ingrese un numero entero y positivo n: " << endl;
    cin >> n;

    cout << "La suma de los " << n << " primeros numeros factoriales es : " << suma(n) << endl;
}