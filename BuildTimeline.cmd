@echo off
cd /d "%~dp0"
"%WINDIR%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /r:System.Web.Extensions.dll /r:System.Drawing.dll /out:runtime\StudioTimeline.exe agent\StudioTimelineAdapter.cs resources\PremiereTimelineWorkflow\RavixPremiereTimelineWorkflow.cs
