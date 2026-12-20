-- CreateEnum
CREATE TYPE "AlertType" AS ENUM ('dolor_intenso', 'fiebre', 'sangrado', 'complicacion');

-- CreateEnum
CREATE TYPE "AlertStatus" AS ENUM ('pendiente', 'confirmada', 'descartada');

-- CreateTable
CREATE TABLE "ClinicalAlert" (
    "id" TEXT NOT NULL,
    "patientId" TEXT NOT NULL,
    "surgeryId" TEXT,
    "symptomReportId" TEXT,
    "postopRecordId" TEXT,
    "type" "AlertType" NOT NULL,
    "message" TEXT NOT NULL,
    "status" "AlertStatus" NOT NULL DEFAULT 'pendiente',
    "reviewedById" TEXT,
    "reviewedAt" TIMESTAMP(3),
    "reviewNote" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "ClinicalAlert_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE INDEX "ClinicalAlert_status_createdAt_idx" ON "ClinicalAlert"("status", "createdAt");

-- CreateIndex
CREATE INDEX "ClinicalAlert_patientId_createdAt_idx" ON "ClinicalAlert"("patientId", "createdAt");

-- AddForeignKey
ALTER TABLE "ClinicalAlert" ADD CONSTRAINT "ClinicalAlert_patientId_fkey" FOREIGN KEY ("patientId") REFERENCES "Patient"("id") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ClinicalAlert" ADD CONSTRAINT "ClinicalAlert_surgeryId_fkey" FOREIGN KEY ("surgeryId") REFERENCES "Surgery"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ClinicalAlert" ADD CONSTRAINT "ClinicalAlert_symptomReportId_fkey" FOREIGN KEY ("symptomReportId") REFERENCES "SymptomReport"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ClinicalAlert" ADD CONSTRAINT "ClinicalAlert_postopRecordId_fkey" FOREIGN KEY ("postopRecordId") REFERENCES "PostopRecord"("id") ON DELETE SET NULL ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "ClinicalAlert" ADD CONSTRAINT "ClinicalAlert_reviewedById_fkey" FOREIGN KEY ("reviewedById") REFERENCES "User"("id") ON DELETE SET NULL ON UPDATE CASCADE;

