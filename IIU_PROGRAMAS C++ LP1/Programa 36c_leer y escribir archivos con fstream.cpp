#include <iostream>
#include <fstream>

using namespace std;

int main() {
	//1.Escribe un archivo
    ofstream salida("notas.txt");
    if (!salida) {
        cout << "Error: No se pudo crear el archivo" << endl;
        return 1;
    }
	salida << "Licia 20" << endl;
    salida << "Juan Carlos 19" << endl;
    salida << "Leo Fabian 15" << endl;
    salida.close();
	//2. Leer el archivo linea por linea
	ifstream entrada("notas.txt");
    string linea;
    if (!entrada) {
        cout << "Error: No se pudo abrir el archivo" << endl;
        return 1;
    }
    int numlin = 0;
    while (getline(entrada, linea)) {
    	numlin++;
        cout << "Linea" << numlin << " : " << linea << endl;
    }
    entrada.close();
    //3. Agregar al final
    ofstream agregar ("notas.txt", ios::app);
	agregar << "Pedro 18" << endl;
	agregar.close();
    return 0;
}