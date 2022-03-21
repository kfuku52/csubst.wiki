**CSUBST** can simulate codon evolution along the rooted tree in `--rooted_tree_file` with convergence in the taxa speficied by `--foreground`. Parameters such as codon frequencies are estimated from `--alignment_file`. Before using `csubst simulate`, please make sure to install [**pyvolve**](https://github.com/sjspielman/pyvolve), which is not automatically installed with CSUBST.

## Usage
```
# Obtain a dataset
csubst dataset --name PGK

# Run csubst simulate
csubst simulate \
--alignment_file alignment.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt \
--num_simulated_site 500 \
--percent_convergent_site 20 \
--percent_biased_sub 90 \
--background_omega 0.2 \
--foreground_omega 5 \
--foreground_scaling_factor 2 \
--convergent_amino_acids random1

# Run csubst analyze
csubst analyze \
--alignment_file simulate.fa \
--rooted_tree_file tree.nwk \
--foreground foreground.txt
```

## Input tree (`tree.nwk`, foreground lineages in color)
<img width="446" alt="image" src="https://user-images.githubusercontent.com/19270515/159277502-88d6a439-37b2-438a-801e-b3ee55a54555.png">

## Input alignment (`alignment.fa`)
<img width="1310" alt="image" src="https://user-images.githubusercontent.com/19270515/159277860-1c1688b7-b5aa-4b9e-9dbc-059d438ea3e6.png">

## Simulated alignment (`simulate.fa`)
<img width="1310" alt="image" src="https://user-images.githubusercontent.com/19270515/159281860-f6b7e8ba-2860-4e9f-8d7b-305a5378b6ac.png">

## Convergence metrics in the foreground branches (`csubst_cb_2.tsv`, `is_fg=="Y"`)

<html xmlns:v="urn:schemas-microsoft-com:vml"
xmlns:o="urn:schemas-microsoft-com:office:office"
xmlns:x="urn:schemas-microsoft-com:office:excel"
xmlns="http://www.w3.org/TR/REC-html40">

<head>

<meta name=ProgId content=Excel.Sheet>
<meta name=Generator content="Microsoft Excel 15">
<link id=Main-File rel=Main-File
href="file:////Users/kef74yk/Library/Group%20Containers/UBF8T346G9.Office/TemporaryItems/msohtmlclip/clip.htm">
<link rel=File-List
href="file:////Users/kef74yk/Library/Group%20Containers/UBF8T346G9.Office/TemporaryItems/msohtmlclip/clip_filelist.xml">
<style>
<!--table
	{mso-displayed-decimal-separator:"\.";
	mso-displayed-thousand-separator:"\,";}
@page
	{margin:1.0in .75in 1.0in .75in;
	mso-header-margin:.5in;
	mso-footer-margin:.5in;}
tr
	{mso-height-source:auto;}
col
	{mso-width-source:auto;}
br
	{mso-data-placement:same-cell;}
td
	{padding-top:1px;
	padding-right:1px;
	padding-left:1px;
	mso-ignore:padding;
	color:black;
	font-size:12.0pt;
	font-weight:400;
	font-style:normal;
	text-decoration:none;
	font-family:Calibri, sans-serif;
	mso-font-charset:0;
	mso-number-format:General;
	text-align:general;
	vertical-align:bottom;
	border:none;
	mso-background-source:auto;
	mso-pattern:auto;
	mso-protection:locked visible;
	white-space:nowrap;
	mso-rotate:0;}
-->
</style>
</head>

<body link="#0563C1" vlink="#954F72">



branch_id_1 | branch_id_2 | dist_bl | dist_node_num | branch_num_fg | branch_num_mg | is_fg | is_mf | is_mg | omega_any2any | omega_any2dif | omega_any2spe | omega_dif2any | omega_dif2dif | omega_dif2spe | omega_spe2any | omega_spe2dif | omega_spe2spe | dNany2any | dNany2dif | dNany2spe | dNdif2any | dNdif2dif | dNdif2spe | dNspe2any | dNspe2dif | dNspe2spe | dSany2any | dSany2dif | dSany2spe | dSdif2any | dSdif2dif | dSdif2spe | dSspe2any | dSspe2dif | dSspe2spe | NCoD | SCoD | N_linreg_residual | S_linreg_residual | N_sub_1 | N_sub_2 | S_sub_1 | S_sub_2 | Nany2any | Nany2dif | Nany2spe | Ndif2any | Ndif2dif | Ndif2spe | Nspe2any | Nspe2dif | Nspe2spe | Sany2any | Sany2dif | Sany2spe | Sdif2any | Sdif2dif | Sdif2spe | Sspe2any | Sspe2dif | Sspe2spe | ENany2any | ENany2dif | ENany2spe | ENdif2any | ENdif2dif | ENdif2spe | ENspe2any | ENspe2dif | ENspe2spe | ESany2any | ESany2dif | ESany2spe | ESdif2any | ESdif2dif | ESdif2spe | ESspe2any | ESspe2dif | ESspe2spe | omega_any2any_nocalib | omega_any2dif_nocalib | omega_any2spe_nocalib | omega_dif2any_nocalib | omega_dif2dif_nocalib | omega_dif2spe_nocalib | omega_spe2any_nocalib | omega_spe2dif_nocalib | omega_spe2spe_nocalib | dSany2any_nocalib | dSany2dif_nocalib | dSany2spe_nocalib | dSdif2any_nocalib | dSdif2dif_nocalib | dSdif2spe_nocalib | dSspe2any_nocalib | dSspe2dif_nocalib | dSspe2spe_nocalib
-- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | --
23 | 51 | 0.2355 | 3 | 2 | 0 | Y | N | N | 2.5765 | 1.9376 | 7.2563 | 0.0048 | 0.004 | 0.933 | 2.467 | 1.8679 | 7.2123 | 2.6394 | 1.5895 | 8.8998 | 0.0033 | 0.0028 | 0.0152 | 2.6975 | 1.6289 | 8.9518 | 1.0244 | 0.8203 | 1.2265 | 0.6927 | 0.7172 | 0.0163 | 1.0934 | 0.872 | 1.2412 | 0.939 | 1.5097 | 0.6402 | 0.5668 | 32.9436 | 14.8129 | 52.4172 | 31.9405 | 5.8089 | 2.9958 | 2.813 | 0.0002 | 0.0001 | 0 | 5.8087 | 2.9957 | 2.813 | 4.0513 | 1.6142 | 2.437 | 0.472 | 0.4716 | 0.0004 | 3.5792 | 1.1426 | 2.4366 | 2.2009 | 1.8848 | 0.3161 | 0.0475 | 0.0457 | 0.0018 | 2.1534 | 1.8391 | 0.3142 | 3.9548 | 1.9678 | 1.987 | 0.6814 | 0.6576 | 0.0238 | 3.2734 | 1.3103 | 1.9631 | 2.5765 | 1.9376 | 7.2563 | 0.0048 | 0.004 | 0.933 | 2.467 | 1.8679 | 7.2123 | 1.0244 | 0.8203 | 1.2265 | 0.6927 | 0.7172 | 0.0163 | 1.0934 | 0.872 | 1.2412



</body>

</html>
