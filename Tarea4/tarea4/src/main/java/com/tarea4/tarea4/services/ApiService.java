package com.tarea4.tarea4.services;

import java.util.List;

import org.springframework.stereotype.Service;

import com.tarea4.tarea4.models.AvisoAdop;
import com.tarea4.tarea4.models.AvisoAdopRepository;
import com.tarea4.tarea4.models.Nota;
import com.tarea4.tarea4.models.NotaRepository;;


@Service
public class ApiService {
    private final AvisoAdopRepository avisoAdopRepository;
    private final NotaRepository notaRepository;
    
    public ApiService(AvisoAdopRepository avisoAdopRepository, NotaRepository notaRepository){
        this.avisoAdopRepository = avisoAdopRepository;
        this.notaRepository = notaRepository;
    }


    public List<AvisoAdop> getTotalAvisos(){
        return avisoAdopRepository.findAll();
    }

    public AvisoAdop getAvisoById(Long id){
        return avisoAdopRepository.findById(id).orElseThrow(() -> new RuntimeException("aviso no encotrado"));
    }


    public Nota addNota(Long id, Double nota){
        AvisoAdop aviso = getAvisoById(id);

        if (!Nota.validateNota(nota)){
            throw new RuntimeException("nota invalida");
        }
        Nota newNota = new Nota(aviso, nota);
        return notaRepository.save(newNota);
    }

    public List<Nota> getNotasByAvisoId(Long id){
        return notaRepository.findByAvisoId(id);
    }

    public Double getPromedio(Long id){
        List<Nota> notas = getNotasByAvisoId(id);
        if (notas.isEmpty()){
            return 0.0;
        }
        Integer total = notas.size();
        Double sum = 0.0;
        for (Nota nota: notas){
            sum += nota.getNota();
        }
        Double prom = (double) sum/total;
        return prom;
    }

    public Double addNotaProm(Long id, Double nota){
        addNota(id, nota);
        return getPromedio(id);
    }
}
