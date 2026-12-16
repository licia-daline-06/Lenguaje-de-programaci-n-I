#include <iostream>
#include <fstream>
#include <string>

using namespace std;

const int MAX_REG = 100;

int cargarRegistros(const string& archivo, string lineas[]) {
    ifstream entrada(archivo);
    if (!entrada) {
        return -1;
    }

    int total = 0;
    string linea;
    while (getline(entrada, linea) && total < MAX_REG) {
        if (!linea.empty()) {
            lineas[total] = linea;
            total++;
        }
    }
    entrada.close();
    return total;
}

bool guardarRegistros(const string& archivo, const string lineas[], int total) {
    ofstream salida(archivo);
    if (!salida) {
        return false;
    }
    for (int i = 0; i < total; i++) {
        salida << lineas[i] << endl;
    }
    salida.close();
    return true;
}

void mostrarTabla(const string lineas[], int total) {
    cout << "LINEA\t\tNOMBRE\t\t\tEDAD\n";

    for (int i = 0; i < total; i++) {
        size_t pos = lineas[i].find_last_of(' ');
        if (pos != string::npos) {
            string nom = lineas[i].substr(0, pos);
            string ed = lineas[i].substr(pos + 1);
            cout << (i + 1) << "\t\t" << nom << "\t\t" << ed << endl;
        } else {
            cout << (i + 1) << "\t\t" << lineas[i] << "\t\t-" << endl;
        }
    }

    if (total == 0) {
        cout << "(No hay registros en el archivo)\n";
    }
}

int main() {
    const string ARCHIVO = "notas.txt";
    string lineas[MAX_REG];
    int opcion;

    do {
        cout << "GESTION DE NOTAS.TXT\n";
        cout << "1. Escribir archivo \n";
        cout << "2. Leer archivo en tabla\n";
        cout << "3. Agregar registro al final \n";
        cout << "4. Modificar un registro\n";
        cout << "5. Borrar un registro\n";
        cout << "6. Salir\n";
        cout << "Seleccione una opcion: ";
        cin >> opcion;
        cin.ignore();

        if (opcion == 1) {
            ofstream salida(ARCHIVO);
            if (!salida) {
                cout << "Error: No se pudo crear el archivo" << endl;
            } else {
                salida << "Licia 20" << endl;
                salida << "Juan Carlos 19" << endl;
                salida << "Leo Fabian 15" << endl;
                salida.close();
                cout << "Archivo escrito con los registros iniciales." << endl;
            }
        } else if (opcion == 2) {
            int total = cargarRegistros(ARCHIVO, lineas);
            if (total == -1) {
                cout << "\nEl archivo 'notas.txt' no existe aun. Creandolo con los datos iniciales...\n";
                ofstream crear(ARCHIVO);
                if (crear) {
                    crear << "Licia 20" << endl;
                    crear << "Juan Carlos 19" << endl;
                    crear << "Leo Fabian 15" << endl;
                    crear.close();
                    total = cargarRegistros(ARCHIVO, lineas);
                }
            }
            if (total >= 0) {
                mostrarTabla(lineas, total);
            } else {
                cout << "Error: No se pudo abrir 'notas.txt'" << endl;
            }
        } else if (opcion == 3) {
            int subop;
            cout << "1. Agregar 'Pedro 18'\n";
            cout << "2. Agregar otro registro manualmente\n";
            cout << "Elija una opcion: ";
            cin >> subop;
            cin.ignore();

            ofstream agregar(ARCHIVO, ios::app);
            if (!agregar) {
                cout << "Error: No se pudo abrir el archivo" << endl;
            } else {
                if (subop == 1) {
                    agregar << "Pedro 18" << endl;
                    cout << "Se agrego 'Pedro 18' al final." << endl;
                } else if (subop == 2) {
                    string nombre;
                    int edad;
                    cout << "Nombre: ";
                    getline(cin, nombre);
                    cout << "Edad: ";
                    cin >> edad;
                    cin.ignore();
                    agregar << nombre << " " << edad << endl;
                    cout << "Registro agregado al final." << endl;
                } else {
                    cout << "Opcion no valida." << endl;
                }
                agregar.close();
            }
        } else if (opcion == 4) {
            int total = cargarRegistros(ARCHIVO, lineas);
            if (total <= 0) {
                cout << "No hay registros para modificar." << endl;
            } else {
                mostrarTabla(lineas, total);
                int num;
                cout << "Ingrese el numero de LINEA a modificar (1-" << total << "): ";
                cin >> num;
                cin.ignore();

                if (num >= 1 && num <= total) {
                    string nuevoNombre;
                    int nuevaEdad;
                    cout << "Nuevo nombre: ";
                    getline(cin, nuevoNombre);
                    cout << "Nueva edad: ";
                    cin >> nuevaEdad;
                    cin.ignore();

                    lineas[num - 1] = nuevoNombre + " " + to_string(nuevaEdad);
                    if (guardarRegistros(ARCHIVO, lineas, total)) {
                        cout << "Registro de la linea " << num << " modificado correctamente." << endl;
                    } else {
                        cout << "Error al guardar los cambios." << endl;
                    }
                } else {
                    cout << "Numero de linea fuera de rango." << endl;
                }
            }
        } else if (opcion == 5) {
            int total = cargarRegistros(ARCHIVO, lineas);
            if (total <= 0) {
                cout << "No hay registros para borrar." << endl;
            } else {
                mostrarTabla(lineas, total);
                int num;
                cout << "Ingrese el numero de LINEA a borrar (1-" << total << "): ";
                cin >> num;
                cin.ignore();

                if (num >= 1 && num <= total) {
                    for (int i = num - 1; i < total - 1; i++) {
                        lineas[i] = lineas[i + 1];
                    }
                    total--;

                    if (guardarRegistros(ARCHIVO, lineas, total)) {
                        cout << "Registro de la linea " << num << " borrado correctamente." << endl;
                    } else {
                        cout << "Error al actualizar el archivo." << endl;
                    }
                } else {
                    cout << "Numero de linea fuera de rango." << endl;
                }
            }
        } else if (opcion == 6) {
            cout << "Saliendo del programa..." << endl;
        } else {
            cout << "Opcion no valida. Intente nuevamente." << endl;
        }

    } while (opcion != 6);

    return 0;
}