/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author usuario
 */
public class Bus {
    private int capacidadTotal;
    private int pasajerosActuales;
    private final double precioPasaje = 1.50;

    public Bus(int capacidadTotal) {
        this.capacidadTotal = capacidadTotal;
        this.pasajerosActuales = 0;
    }

    public void subirPasajeros(int cantidad) {
        if (pasajerosActuales + cantidad <= capacidadTotal) {
            pasajerosActuales += cantidad;
            System.out.println("Subieron " + cantidad + " pasajeros.");
        } else {
            int disponibles = capacidadTotal - pasajerosActuales;
            System.out.println("No hay suficientes asientos. Solo pueden subir " + disponibles + " pasajeros.");
        }
    }

    public double cobrarPasaje() {
        double total = pasajerosActuales * precioPasaje;
        System.out.println("Se cobro un total de Bs. " + total);
        return total;
    }

    public int asientosDisponibles() {
        int disponibles = capacidadTotal - pasajerosActuales;
        System.out.println("Asientos disponibles: " + disponibles);
        return disponibles;
    }
}
