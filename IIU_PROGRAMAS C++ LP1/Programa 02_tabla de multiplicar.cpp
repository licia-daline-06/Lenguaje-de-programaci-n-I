#include <iostream>
using namespace std;
//variable global
int n;

//prototipo de la funcion 
void mostrarTabla(int);//modular*

int main() {
    cout << "ingrese primer numero: ";
    cin >> n;
    cout << "ingrese segundo numero: ";
    cin >> n;
    cout << "\nTABLA DE MULTIPLICAR DEL " << n << "\n";
    mostrarTabla(n);
    return 0;
}
void mostrarTabla(int n){
	int i;
	for (i=1 ; i <= 10; i++){

		cout << n << " x " << i << " = " << n*i << endl;
	}
}
