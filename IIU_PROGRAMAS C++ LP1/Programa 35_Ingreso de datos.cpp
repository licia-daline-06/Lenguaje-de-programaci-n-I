#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre[30];
    char paterno[30];
    char materno[30];
    char completo[95];
    int edad;
    int nota;

    cout << "Nombre: ";
    cin.getline(nombre, 30);        
    cout << "Apellido paterno: ";
    cin.getline(paterno, 30);
    cout << "Apellido materno: ";
    cin.getline(materno, 30);
	cout << "Edad: ";
    cin >> edad;
    cout << "Nota: ";
    cin >> nota;
    
	cout << "Tu nombre tiene " << strlen(nombre) << " letras\n" << endl;
	
	strcpy(completo, nombre);
    strcat(completo, " ");
    strcat(completo, paterno);
    strcat(completo, " ");
    strcat(completo, materno);
    
    cout << "NOMBRE\t\tA. PATERNO\tA. MATERNO\tEDAD\t\tNOTA\n";
    cout << nombre << "\t\t" << paterno << "\t\t" << materno << "\t\t" << edad << "\t\t" << nota << endl;
    
    return 0;
}