/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */

/**
 *
 * @author usuario
 */
public class Main {
    public static void main(String[] args) {
        Bus miBus = new Bus(30);
        miBus.subirPasajeros(10);
        miBus.subirPasajeros(5);
        miBus.cobrarPasaje();
        miBus.asientosDisponibles();
    }
}

