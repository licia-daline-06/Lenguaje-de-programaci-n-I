#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
	//1.Escribe un archivo
    ofstream salida("notas.txt");
    if (!salida) {
        cout << "Error: No se pudo crear el archivo" << endl;
        return 1;
    }
	salida << "Licia Aline 20" << endl;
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
    cout << "LINEA\t\tNOMBRE\t\t\tEDAD\n";
    int numlin = 0;
    while (getline(entrada, linea)) {
    	numlin++;
        size_t pos = linea.find_last_of(' ');
        string nombre = linea.substr(0, pos);
        string edad = linea.substr(pos + 1);
        cout << numlin << "\t\t" << nombre << "\t\t" << edad << endl;
    }
    entrada.close();
    //3. Agregar al final
    ofstream agregar ("notas.txt", ios::app);
	agregar << "Pedro 18" << endl;
	agregar.close();
    return 0;
}