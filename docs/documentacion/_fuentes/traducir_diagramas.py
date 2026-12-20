"""Traduce al español los nombres que muestran el DER y el diagrama de clases.
Los nombres del código (schema.prisma) se conservan en la tabla de correspondencia del documento DER."""
import re, sys
ENT = {
 "User":"Usuario","UserRole":"RolUsuario","Patient":"Paciente","OperatingRoom":"Quirófano","Surgery":"Cirugía",
 "SurgeryStatusHistory":"HistorialEstado","Appointment":"Turno","ChecklistTemplate":"PlantillaChecklist",
 "SurgeryChecklistItem":"ItemChecklist","SymptomReport":"ReporteSíntomas","PostopRecord":"ControlPostoperatorio",
 "ClinicalAlert":"AlertaClínica","FcmToken":"TokenDispositivo","EmailLog":"RegistroEmail",
 "PatientMessage":"MensajePaciente","PatientInquiry":"ConsultaPaciente","SurgeryCodeCounter":"ContadorCódigos",
 "History":"HistoriaClínica",
}
ENUM = {"AppRole":"Rol","SurgeryStatus":"EstadoCirugía","AlertType":"TipoAlerta","AlertStatus":"EstadoAlerta",
 "InquiryUrgency":"UrgenciaConsulta","InquiryStatus":"EstadoConsulta"}
TIPO = {"String":"Texto","Boolean":"Booleano","DateTime":"FechaHora","Int":"Entero"}
CAMPO = {
 "passwordHash":"hash_contraseña","fullName":"nombre_completo","active":"activo","createdAt":"creado_en",
 "updatedAt":"actualizado_en","userId":"id_usuario","role":"rol","firstName":"nombre","lastName":"apellido",
 "documentId":"dni","birthDate":"fecha_nacimiento","phone":"teléfono","address":"dirección",
 "bloodType":"grupo_sanguíneo","allergies":"alergias","notes":"notas","deletedAt":"eliminado_en","code":"código",
 "name":"nombre","floor":"piso","publicCode":"código_seguimiento","patientId":"id_paciente",
 "operatingRoomId":"id_quirófano","procedure":"procedimiento","surgeonName":"cirujano",
 "scheduledAt":"fecha_programada","startedAt":"inicio","endedAt":"fin","status":"estado",
 "waitingRoom":"sala_espera","priority":"prioridad","surgeryId":"id_cirugía","changedBy":"cambiado_por",
 "note":"nota","type":"tipo","label":"descripción","order":"orden","checked":"verificado",
 "checkedAt":"verificado_en","checkedBy":"verificado_por","patientChecked":"marcado_paciente",
 "patientCheckedAt":"marcado_paciente_en","symptoms":"síntomas","painLevel":"nivel_dolor",
 "reportedAt":"reportado_en","evolution":"evolución","medication":"medicación","compliance":"cumplimiento",
 "observations":"observaciones","createdBy":"creado_por","symptomReportId":"id_reporte_síntomas",
 "postopRecordId":"id_control_postop","message":"mensaje","reviewedById":"validado_por",
 "reviewedAt":"validado_en","reviewNote":"nota_validación","platform":"plataforma","to":"destinatario",
 "subject":"asunto","authorId":"id_autor","body":"cuerpo","emailStatus":"estado_email","urgency":"urgencia",
 "dueAt":"vence_en","reply":"respuesta","answeredById":"respondido_por","answeredAt":"respondido_en",
 "prefix":"prefijo","last":"último","pass":"clave",
}
MET = {"hasPermission":"tienePermiso","login":"iniciarSesion","push":"enviarPush","email(dest":"enviarEmail(dest"}
D = {**ENT, **ENUM, **TIPO, **CAMPO}
tok = re.compile(r"[A-Za-z_]+")
def tr_text(t):
    t = t.replace(": void", "")
    t = re.sub(r"\+ hasPermission", "+ tienePermiso", t); t = re.sub(r"\+ login\(", "+ iniciarSesion(", t)
    t = t.replace("+ push(", "+ enviarPush(").replace("+ email(dest", "+ enviarEmail(dest")
    return tok.sub(lambda m: D.get(m.group(0), m.group(0)), t)
def tr_dot(src):
    # sólo el texto visible dentro de las celdas <TD>…</TD> (los identificadores de nodos no se tocan)
    def celda(m):
        inner = re.sub(r">([^<>]+)<", lambda t: ">" + tr_text(t.group(1)) + "<", ">" + m.group(2) + "<")[1:-1]
        return m.group(1) + inner + m.group(3)
    src = re.sub(r"(<TD[^>]*>)(.*?)(</TD>)", celda, src, flags=re.S)
    # etiquetas de aristas con nombre de campo: label="userId"
    src = re.sub(r'(\blabel=")([A-Za-z_]+)(")', lambda m: m.group(1) + D.get(m.group(2), m.group(2)) + m.group(3), src)
    return src
if __name__ == "__main__":
    for p in sys.argv[1:]:
        s = open(p, encoding="utf-8").read(); open(p, "w", encoding="utf-8").write(tr_dot(s)); print("traducido:", p)
