<#
.SYNOPSIS
PowerShell runner for standalone skill repository rtl-retail-site-selection-feasibility.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/rtl-retail-site-selection-feasibility'
)

$ErrorActionPreference = 'Stop'
$SkillId = '223'
$SkillSlug = 'rtl-retail-site-selection-feasibility'
$RepoUrl = 'https://github.com/vbc-official/rtl-retail-site-selection-feasibility.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin mặt bằng dự kiến'; Detail = 'Diện tích sàn, mặt tiền, vỉa hè/chỗ đỗ xe, hiện trạng kết cấu, giá thuê, tiền cọc, chu kỳ tăng giá và thời hạn thuê.' },
    @{ Field = 'Dữ liệu khảo sát khu vực'; Detail = 'Lưu lượng người/xe qua lại (Traffic Count) theo khung giờ sáng/trưa/tối, ngày thường/cuối tuần; mật độ dân cư và đối thủ bán kính 500m-1km.' },
    @{ Field = 'Thông số mô hình kinh doanh'; Detail = 'Giá trị đơn hàng trung bình (AOV), Biên lợi nhuận gộp (%), Tỷ lệ chuyển đổi dự kiến (Conversion Rate).' },
    @{ Field = 'Dự toán chi phí đầu tư & Vận hành'; Detail = 'Chi phí cải tạo sửa chữa (CAPEX), hàng hóa trưng bày ban đầu, lương nhân sự, điện nước và marketing khai trương.' }
)
$Checklist = @(
    'Bảng chấm điểm đánh giá mặt bằng bán lẻ (Site Selection Scorecard) theo trọng số.',
    'Biểu mẫu ghi chép kết quả đếm Traffic thực địa và bản đồ đối thủ xung quanh.',
    'File Excel mô hình tài chính tính Điểm hòa vốn (Break-even), P&L dự kiến 12 tháng và Thời gian hoàn vốn.',
    'Checklist kiểm tra pháp lý mặt bằng và các điều khoản bắt buộc khi đàm phán Hợp đồng thuê.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Đánh giá khả thi mặt bằng mở điểm bán lẻ mới (lưu lượng và điểm hòa vốn)'
            Category = 'Bán lẻ, POS, Kho vận & Chuỗi cung ứng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
