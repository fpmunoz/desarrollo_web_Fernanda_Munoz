package com.tarea4.tarea4.models;

import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;

import java.time.LocalDateTime;


@Entity
@Table(name = "aviso_adopcion")
public class AvisoAdop {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotNull
    private LocalDateTime fecha_ingreso;

    @NotNull
    @ManyToOne
    @JoinColumn(name = "comuna_id")
    private Comuna comuna;

    private String sector;

    @NotNull
    private String nombre;

    @NotNull
    private String email;

    private String celular;

    @NotNull
    @Enumerated(EnumType.STRING)
    private Tipo tipo;

    @NotNull
    private Integer cantidad;

    @NotNull
    private Integer edad;

    @NotNull
    @Enumerated(EnumType.STRING)
    private UnidadMedida unidad_medida;

    @NotNull
    private LocalDateTime fecha_entrega;

    @Column(columnDefinition = "TEXT")
    private String descripcion;

    public AvisoAdop(){}

    public AvisoAdop(Comuna comuna, String sector, 
        String nombre, String email, String celular, 
        Tipo tipo, Integer cantidad, Integer edad, 
        UnidadMedida unidad_medida, LocalDateTime fecha_entrega, 
        String descripcion){
            this.comuna = comuna;
            this.sector = sector;
            this.nombre = nombre;
            this.email = email;
            this.celular = celular;
            this.tipo = tipo;
            this.cantidad = cantidad;
            this.edad = edad;
            this.unidad_medida = unidad_medida;
            this.fecha_entrega = fecha_entrega;
            this.descripcion = descripcion;
    }


    //-----------------------------

    public Long getId(){
        return id;
    }

    public String getNombre(){
        return nombre;
    }

    public Comuna getComuna(){
        return comuna;
    }

    public String getSector(){
        return sector;
    }

    public String getEmail(){
        return email;
    }

    public String getCelular(){
        return celular;
    }

    public Tipo getTipo(){
        return tipo;
    }

    public Integer getCantidad(){
        return cantidad;
    }

    public Integer getEdad(){
        return edad;
    }

    public UnidadMedida getUnidad_medida(){
        return unidad_medida;
    }

    public LocalDateTime getFecha_entrega(){
        return fecha_entrega;
    }

    public LocalDateTime getFecha_ingreso(){
        return fecha_ingreso;
    }

    public String getDescripcion(){
        return descripcion;
    }
}