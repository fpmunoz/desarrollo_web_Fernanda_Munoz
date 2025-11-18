package com.tarea4.tarea4.models;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import jakarta.validation.constraints.NotNull;

@Entity
@Table(name = "nota")
public class Nota {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @NotNull
    @ManyToOne
    @JoinColumn(name = "aviso_id", nullable = false)
    private AvisoAdop aviso;

    @NotNull
    private Double nota;

    public Nota(){}

    public Nota(AvisoAdop aviso, Double nota){
        this.aviso = aviso;
        this.nota = nota;
    }


    //-----------------------------

    public Long getId(){
        return id;
    }

    public AvisoAdop getAviso(){
        return aviso;
    }

    public Double getNota(){
        return nota;
    }


    public static Boolean validateNota(Double nota) {
        return (nota >= 1) && (nota<=7) && (nota!=null);
    }
}
