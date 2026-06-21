{{/*
Expand the name of the chart.
*/}}
{{- define "http-headers-inspector.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
*/}}
{{- define "http-headers-inspector.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "http-headers-inspector.labels" -}}
helm.sh/chart: {{ include "http-headers-inspector.name" . }}-{{ .Chart.Version }}
{{ include "http-headers-inspector.selectorLabels" . }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Selector labels
*/}}
{{- define "http-headers-inspector.selectorLabels" -}}
app.kubernetes.io/name: {{ include "http-headers-inspector.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}
